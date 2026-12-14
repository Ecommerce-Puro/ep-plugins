#!/usr/bin/env python3
import argparse
from pathlib import Path
from PIL import Image


def fit_cover(img, width, height):
    src_ratio = img.width / img.height
    dst_ratio = width / height
    if src_ratio > dst_ratio:
        new_h = height
        new_w = round(new_h * src_ratio)
    else:
        new_w = width
        new_h = round(new_w / src_ratio)
    img = img.resize((new_w, new_h), Image.Resampling.LANCZOS)
    left = max(0, (new_w - width) // 2)
    top = max(0, (new_h - height) // 2)
    return img.crop((left, top, left + width, top + height))


def main():
    p = argparse.ArgumentParser(description="Resize/crop a banner to an exact Mercado Livre size.")
    p.add_argument("input")
    p.add_argument("output")
    p.add_argument("--width", type=int, required=True)
    p.add_argument("--height", type=int, required=True)
    p.add_argument("--quality", type=int, default=92)
    args = p.parse_args()

    src = Image.open(args.input).convert("RGB")
    out = fit_cover(src, args.width, args.height)
    path = Path(args.output)
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.suffix.lower() in {".jpg", ".jpeg"}:
        out.save(path, quality=args.quality, optimize=True)
    elif path.suffix.lower() == ".webp":
        out.save(path, quality=args.quality, method=6)
    else:
        out.save(path, optimize=True)
    print(f"saved {path} {out.width}x{out.height}")


if __name__ == "__main__":
    main()
