#!/usr/bin/env python3
"""
Đồng nhất ảnh bìa cho toàn site — xuất bìa 16:9 (1920x1080) từ ảnh gốc.

Quy tắc:
  • Ảnh gốc rộng (tỉ lệ >= 1.2)  -> cắt giữa thành 16:9.
  • Ảnh gốc gần vuông / dọc       -> nền mờ (blur + tối) cùng ảnh, KHÔNG cắt mất hình.
  • Mọi bìa đều qua một bước "grade" nhẹ: kéo độ sáng trung bình về cùng một mức,
    thêm chút tương phản + bão hoà -> nhìn như một bộ showreel.

Chạy:
    python3 tools/make-covers.py

Đầu vào : data/projects.json  (trường "cover", "coverRaw")
Đầu ra  : assets/img/work/covers/<slug>.jpg
          data/projects.json   (cập nhật "cover" -> bìa 16:9, giữ "coverRaw")
"""
import json
import os

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageStat

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data", "projects.json")
OUT_DIR = os.path.join(ROOT, "assets", "img", "work", "covers")

W, H = 1920, 1080
TARGET_MEAN = 112.0          # độ sáng trung bình mục tiêu cho mọi bìa
CROP_MIN_RATIO = 1.2         # >= mức này thì cắt, nhỏ hơn thì dùng nền mờ
QUALITY = 84


def load(path):
    im = Image.open(path).convert("RGB")
    if im.width > 2400:
        im = im.resize((2400, round(im.height * 2400 / im.width)), Image.LANCZOS)
    return im


def crop_16x9(im):
    """Cắt giữa thành 16:9."""
    target = W / H
    ratio = im.width / im.height
    if ratio > target:
        new_w = round(im.height * target)
        left = (im.width - new_w) // 2
        return im.crop((left, 0, left + new_w, im.height))
    new_h = round(im.width / target)
    top = (im.height - new_h) // 2
    return im.crop((0, top, im.width, top + new_h))


def blurred_plate(im):
    """Nền mờ phủ kín khung + ảnh gốc thu nhỏ đặt giữa (không mất hình)."""
    bg = crop_16x9(im).resize((W // 4, H // 4), Image.LANCZOS)
    bg = bg.filter(ImageFilter.GaussianBlur(14)).resize((W, H), Image.LANCZOS)
    bg = ImageEnhance.Brightness(bg).enhance(0.42)
    bg = ImageEnhance.Color(bg).enhance(0.9)

    fg = im.copy()
    scale = (H * 0.92) / fg.height
    if fg.width * scale > W * 0.92:
        scale = (W * 0.92) / fg.width
    fg = fg.resize((max(1, round(fg.width * scale)), max(1, round(fg.height * scale))), Image.LANCZOS)

    canvas = bg
    x = (W - fg.width) // 2
    y = (H - fg.height) // 2
    # quầng tối mờ quanh ảnh cho tách khỏi nền (không dùng bóng cứng)
    halo = Image.new("L", (fg.width + 120, fg.height + 120), 0)
    ImageDraw.Draw(halo).rectangle((60, 60, 60 + fg.width, 60 + fg.height), fill=150)
    halo = halo.filter(ImageFilter.GaussianBlur(34))
    canvas.paste(Image.new("RGB", halo.size, (0, 0, 0)), (x - 60, y - 60), halo)
    canvas.paste(fg, (x, y))
    return canvas


def grade(im):
    """Kéo độ sáng về cùng một mức + tương phản/bão hoà nhẹ."""
    mean = ImageStat.Stat(im.convert("L")).mean[0] or 1.0
    gain = max(0.90, min(1.12, TARGET_MEAN / mean))
    im = ImageEnhance.Brightness(im).enhance(gain)
    im = ImageEnhance.Contrast(im).enhance(1.05)
    im = ImageEnhance.Color(im).enhance(1.04)
    return im


def main():
    data = json.load(open(DATA, encoding="utf-8"))
    projects = data["projects"]
    os.makedirs(OUT_DIR, exist_ok=True)

    for i, p in enumerate(projects, start=1):
        raw = p.get("coverRaw") or p["cover"]
        src = os.path.join(ROOT, raw)
        if not os.path.exists(src):
            print(f"  ! thiếu ảnh: {raw}")
            continue

        im = load(src)
        ratio = im.width / im.height
        mode = "crop" if ratio >= CROP_MIN_RATIO else "blur"
        out = crop_16x9(im) if mode == "crop" else blurred_plate(im)
        out = grade(out.resize((W, H), Image.LANCZOS))

        name = f'{i:02d}-{p["slug"]}.jpg'
        dst_rel = f"assets/img/work/covers/{name}"
        out.save(os.path.join(ROOT, dst_rel), "JPEG", quality=QUALITY, optimize=True, progressive=True)

        p["coverRaw"] = raw
        p["cover"] = dst_rel
        print(f'  № {i:02d} {p["slug"]:26s} {mode:4s} {ratio:4.2f} -> {dst_rel}')

    json.dump(data, open(DATA, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(f"✔ {len(projects)} bìa 16:9 → assets/img/work/covers/")
    print("✔ data/projects.json đã cập nhật (cover = bìa mới, coverRaw = ảnh gốc)")


if __name__ == "__main__":
    main()
