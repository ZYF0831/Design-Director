#!/usr/bin/env python3
"""Offline artifact checks. PASS applies only to measured, supported checks."""
import argparse
import json
import math
import re
import struct
import sys
import zipfile
import zlib
from pathlib import Path
from xml.etree import ElementTree as ET

def result(name, status, detail):
    return {"check": name, "status": status, "detail": detail}

def finish(rows):
    for row in rows:
        print(json.dumps(row, ensure_ascii=False))
    if any(r["status"] == "FAIL" for r in rows):
        return 1
    if not rows or any(r["status"] == "NOT_RUN" for r in rows):
        return 2
    return 0

def rgb(value):
    if not isinstance(value, str) or not re.fullmatch(r"#[0-9a-fA-F]{6}", value):
        raise ValueError("Require opaque #RRGGBB measured colors")
    return [int(value[i:i+2], 16) / 255 for i in (1, 3, 5)]

def luminance(color):
    return sum(w * (c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4)
               for w, c in zip((.2126, .7152, .0722), rgb(color)))

def web(args):
    data = json.loads(Path(args.metrics).read_text(encoding="utf-8"))
    rows = []
    views = data.get("viewports", [])
    if not views:
        rows.append(result("horizontal-overflow", "NOT_RUN", "No measured viewport"))
    for v in views:
        w, sw = float(v["width"]), float(v["scrollWidth"])
        if not all(math.isfinite(x) for x in (w, sw)) or w <= 0 or sw < 0:
            raise ValueError("Invalid viewport measurements")
        rows.append(result("horizontal-overflow", "PASS" if sw <= w + 1 else "FAIL",
                           f'{v.get("name", "viewport")}: viewport={w:g}, scroll={sw:g} CSS px'))
    samples = data.get("contrast", [])
    if not samples:
        rows.append(result("text-contrast", "NOT_RUN", "No opaque text/background samples"))
    for s in samples:
        fg, bg = sorted((luminance(s["foreground"]), luminance(s["background"])))
        size, weight = float(s["font_px"]), float(s["weight"])
        if not all(math.isfinite(x) for x in (size, weight)) or size <= 0:
            raise ValueError("Invalid font measurements")
        minimum = 3 if size >= 24 or (size >= 18.6666667 and weight >= 700) else 4.5
        ratio = (bg + .05) / (fg + .05)
        rows.append(result("text-contrast", "PASS" if ratio + 1e-9 >= minimum else "FAIL",
                           f'{s.get("name", "sample")}: {ratio:.2f}:1; minimum {minimum}:1'))
    for name in data.get("unmeasured", []):
        rows.append(result("unmeasured", "NOT_RUN", str(name)))
    return rows

def png_info(path, border):
    with path.open("rb") as f:
        head = f.read(33)
        if len(head) != 33 or head[:8] != b"\x89PNG\r\n\x1a\n" or head[8:16] != b"\x00\x00\x00\x0dIHDR":
            raise ValueError("Not a PNG with valid IHDR: " + str(path))
        w, h, depth, color, comp, filt, interlace = struct.unpack(">IIBBBBB", head[16:29])
        if not w or not h or comp or filt:
            raise ValueError("Invalid PNG IHDR: " + str(path))
        if not border:
            return w, h, None
        if (depth, color, interlace) != (8, 6, 0) or w * h > 8_000_000:
            return w, h, "unsupported"
        if border * 2 >= min(w, h):
            raise ValueError("Padding must be smaller than half the image")
        packed = bytearray()
        while True:
            chunk = f.read(8)
            if len(chunk) != 8:
                raise ValueError("Truncated PNG: " + str(path))
            size, kind = struct.unpack(">I4s", chunk)
            if size > 64_000_000 or len(packed) + size > 64_000_000:
                raise ValueError("PNG too large for border check")
            raw = f.read(size)
            crc = f.read(4)
            if len(raw) != size or len(crc) != 4:
                raise ValueError("Truncated PNG chunk")
            if zlib.crc32(kind + raw) != struct.unpack(">I", crc)[0]:
                raise ValueError("PNG CRC mismatch")
            if kind == b"IDAT":
                packed.extend(raw)
            if kind == b"IEND":
                break
        stride = w * 4
        expected = h * (stride + 1)
        dec = zlib.decompressobj()
        raw = dec.decompress(packed, expected + 1)
        if len(raw) != expected or not dec.eof:
            raise ValueError("Invalid PNG scanline data")
        prev = bytearray(stride)
        hits = 0
        for y in range(h):
            off = y * (stride + 1)
            ft = raw[off]
            if ft > 4:
                raise ValueError("Unknown PNG filter")
            row = bytearray(raw[off+1:off+1+stride])
            for i in range(stride):
                a = row[i-4] if i >= 4 else 0
                b = prev[i]
                c = prev[i-4] if i >= 4 else 0
                if ft == 1:
                    p = a
                elif ft == 2:
                    p = b
                elif ft == 3:
                    p = (a+b)//2
                elif ft == 4:
                    x = a+b-c
                    da, db, dc = abs(x-a), abs(x-b), abs(x-c)
                    p = a if da <= db and da <= dc else b if db <= dc else c
                else:
                    p = 0
                row[i] = (row[i] + p) & 255
            for x in range(w):
                if (y < border or y >= h-border or x < border or x >= w-border) and row[4*x+3]:
                    hits += 1
            prev = row
        return w, h, hits

def png(args):
    paths = sorted(Path(args.directory).glob("*.png"))
    if not paths:
        return [result("png-files", "FAIL", "No PNG files")]
    info = [(p, png_info(p, args.clear_border)) for p in paths]
    target = (args.width, args.height) if args.width else info[0][1][:2]
    rows = [result("frame-size", "PASS" if all(v[:2] == target for _, v in info) else "FAIL",
                   f"{len(paths)} files; expected {target}; mismatches: " +
                   ", ".join(p.name for p, v in info if v[:2] != target))]
    if args.count is not None:
        rows.append(result("frame-count", "PASS" if len(paths) == args.count else "FAIL",
                           f"{len(paths)} vs {args.count}"))
    if args.clear_border:
        for p, (_, _, hits) in info:
            status = "NOT_RUN" if hits == "unsupported" else "PASS" if hits == 0 else "FAIL"
            rows.append(result("clear-border", status, f"{p.name}: {hits} nontransparent padding pixels; 8-bit RGBA noninterlaced only"))
    return rows

A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"

def pptx(args):
    rows = []
    with zipfile.ZipFile(args.file) as z:
        names = sorted(n for n in z.namelist() if re.fullmatch(r"ppt/slides/slide\d+\.xml", n))
        if not names:
            return [result("slides", "FAIL", "No slide XML")]
        if args.slides is not None:
            rows.append(result("slide-count", "PASS" if len(names) == args.slides else "FAIL",
                               f"{len(names)} vs {args.slides}"))
        fonts = set()
        for n in names:
            if z.getinfo(n).file_size > 10_000_000:
                raise ValueError("Slide XML too large")
            root = ET.fromstring(z.read(n))
            count = sum(len("".join((x.text or "").split())) for x in root.iter(A + "t"))
            fonts.update(x.get("typeface") for tag in ("latin", "ea", "cs", "sym")
                         for x in root.iter(A + tag) if x.get("typeface") and not x.get("typeface").startswith("+"))
            if args.max_chars is not None:
                rows.append(result("slide-text-budget", "PASS" if count <= args.max_chars else "FAIL",
                                   f"{n}: {count} non-whitespace text characters vs {args.max_chars}"))
        if args.max_explicit_fonts is not None:
            rows.append(result("explicit-font-budget", "PASS" if len(fonts) <= args.max_explicit_fonts else "FAIL",
                               f"{len(fonts)} explicit slide XML font names: {', '.join(sorted(fonts))}; excludes theme/inherited fonts"))
        if not rows:
            rows.append(result("pptx-budgets", "NOT_RUN", f"{len(names)} slide parts; supply project budgets"))
    return rows

def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="kind", required=True)
    w = sub.add_parser("web")
    w.add_argument("metrics", help="Measured viewport and opaque contrast samples JSON")
    s = sub.add_parser("png")
    s.add_argument("directory")
    s.add_argument("--width", type=int)
    s.add_argument("--height", type=int)
    s.add_argument("--count", type=int)
    s.add_argument("--clear-border", type=int, default=0, help="Only if transparent padding is required")
    t = sub.add_parser("pptx")
    t.add_argument("file")
    t.add_argument("--slides", type=int)
    t.add_argument("--max-chars", type=int)
    t.add_argument("--max-explicit-fonts", type=int)
    a = p.parse_args()
    if a.kind == "png" and (bool(a.width) != bool(a.height) or a.clear_border < 0 or
                            any(v is not None and v <= 0 for v in (a.width, a.height, a.count))):
        p.error("Supply positive width and height together; count positive; border >= 0")
    if a.kind == "pptx" and any(v is not None and v <= 0 for v in (a.slides, a.max_chars, a.max_explicit_fonts)):
        p.error("Budgets must be positive")
    try:
        return finish({"web": web, "png": png, "pptx": pptx}[a.kind](a))
    except (OSError, ValueError, TypeError, KeyError, struct.error, zlib.error, zipfile.BadZipFile, ET.ParseError) as e:
        return finish([result("input", "FAIL", str(e))])

if __name__ == "__main__":
    sys.exit(main())
