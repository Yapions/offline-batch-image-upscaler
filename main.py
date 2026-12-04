#!/usr/bin/env python3
'''Offline batch image upscaler demo, inspired by Upscayl.'''
import argparse
from pathlib import Path
from PIL import Image

SUPPORTED = {'.png', '.jpg', '.jpeg', '.webp', '.bmp'}

def upscale_one(src: Path, dst: Path, scale: int, method: str) -> None:
    with Image.open(src) as im:
        im = im.convert('RGB')
        size = (im.width * scale, im.height * scale)
        resample = {
            'nearest': Image.Resampling.NEAREST,
            'bilinear': Image.Resampling.BILINEAR,
            'bicubic': Image.Resampling.BICUBIC,
        }[method]
        out = im.resize(size, resample)
        dst.parent.mkdir(parents=True, exist_ok=True)
        out.save(dst)
        print(f'[OK] {src.name} -> {dst} ({size[0]}x{size[1]})')

def main() -> None:
    p = argparse.ArgumentParser(description='Offline batch image upscaler demo')
    p.add_argument('input', type=Path, help='input image file or directory')
    p.add_argument('-o', '--output', type=Path, default=Path('upscaled'))
    p.add_argument('-s', '--scale', type=int, default=4, choices=[2, 4])
    p.add_argument('-m', '--method', default='bicubic', choices=['nearest', 'bilinear', 'bicubic'])
    args = p.parse_args()

    if args.input.is_file():
        files = [args.input]
    else:
        files = sorted(f for f in args.input.rglob('*') if f.suffix.lower() in SUPPORTED)
    if not files:
        raise SystemExit('No supported images found.')

    for src in files:
        rel = src.name if args.input.is_file() else src.relative_to(args.input)
        upscale_one(src, args.output / rel, args.scale, args.method)

if __name__ == '__main__':
    main()
