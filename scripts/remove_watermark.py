#!/usr/bin/env python3
"""擦除模板图右下角的水印/落款（如 voxCAT）。

原理：水印位于右下角纯色米黄纸底上，直接用周围背景色填充该区域即可。
输出一份无水印模板，供后续生成时使用（避免模型继承模板水印）。

用法：
    python remove_watermark.py [输入图] [输出图]

默认：assets/高雅人士.jpg -> assets/高雅人士_clean.jpg
"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw

DEFAULT_IN = "assets/高雅人士.jpg"
DEFAULT_OUT = "assets/高雅人士_clean.jpg"


def remove_watermark(in_path, out_path, box=None):
    img = Image.open(in_path).convert("RGB")
    w, h = img.size

    # 水印区域（右下角，按比例）——可手动调整
    if box is None:
        # (left, top, right, bottom) 百分比
        box = (0.92, 0.965, 1.0, 1.0)

    left = int(w * box[0])
    top = int(h * box[1])
    right = int(w * box[2])
    bottom = int(h * box[3])

    # 采样水印区域上方紧邻的一行背景色（纯色纸底）
    # 取水印框顶部往上 2~4 像素处的平均色作为填充色
    sample_y = max(0, top - 4)
    from PIL import ImageStat
    region = img.crop((left, sample_y, right, sample_y + 3))
    avg = tuple(int(c) for c in ImageStat.Stat(region).mean)

    # 用平均背景色填充水印区域
    draw = ImageDraw.Draw(img)
    draw.rectangle([left, top, right, bottom], fill=avg)

    img.save(out_path)
    print(f"已擦除水印区域 ({left},{top})-({right},{bottom})，填充色 {avg}")
    print(f"输出: {out_path}")


if __name__ == "__main__":
    in_path = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_IN
    out_path = sys.argv[2] if len(sys.argv) > 2 else DEFAULT_OUT
    remove_watermark(in_path, out_path)
