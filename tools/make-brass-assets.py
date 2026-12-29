#!/usr/bin/env python3
"""
Sinh bộ asset đồ hoạ "brass" cho site — SVG thuần, không phụ thuộc mạng.

Chạy:
    python3 tools/make-brass-assets.py

Đầu ra: assets/img/brass/*.svg
    rivet.svg          đinh tán (bi cầu có highlight + rim tối)
    corner-bracket.svg nẹp góc có filigree
    frame-bezel.svg    khung viền dùng border-image (4 góc + đường kép)
    btn-plate.svg      mặt nút kim loại phay (bevel + vân + khắc)
    tag-plate.svg      tem nhỏ dập nổi (tag, nhãn №)
    marquee-rail.svg   nẹp ngang lặp lại cho dải chữ chạy
    gear.svg           bánh răng đồ hoạ (vạch phân cách)
    screw-head.svg     đầu vít (dùng cho nút)
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "img", "brass")

# bảng màu đồng dùng chung
BRASS = """
    <linearGradient id="brass" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#fbebc4"/>
      <stop offset=".18" stop-color="#f0ce8a"/>
      <stop offset=".48" stop-color="#d8a94b"/>
      <stop offset=".72" stop-color="#b98a35"/>
      <stop offset="1" stop-color="#7d5c24"/>
    </linearGradient>
    <linearGradient id="brassH" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#8a6a2f"/>
      <stop offset=".2" stop-color="#f7e3b4"/>
      <stop offset=".5" stop-color="#d8a94b"/>
      <stop offset=".8" stop-color="#f7e3b4"/>
      <stop offset="1" stop-color="#8a6a2f"/>
    </linearGradient>
    <radialGradient id="ball" cx="36%" cy="30%" r="72%">
      <stop offset="0" stop-color="#fffaf0"/>
      <stop offset=".28" stop-color="#f7e3b4"/>
      <stop offset=".58" stop-color="#d8a94b"/>
      <stop offset=".82" stop-color="#a87f3a"/>
      <stop offset="1" stop-color="#5a3f1c"/>
    </radialGradient>
    <radialGradient id="rimShade" cx="50%" cy="50%" r="50%">
      <stop offset=".68" stop-color="#000" stop-opacity="0"/>
      <stop offset=".92" stop-color="#000" stop-opacity=".35"/>
      <stop offset="1" stop-color="#000" stop-opacity=".6"/>
    </radialGradient>
"""

GRAIN = """
    <filter id="grain" x="0" y="0" width="100%" height="100%">
      <feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="2" stitchTiles="stitch" result="n"/>
      <feColorMatrix in="n" type="saturate" values="0"/>
    </filter>
"""

FILES = {}

# ---------------------------------------------------------------- đinh tán
FILES["rivet.svg"] = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" width="32" height="32">
  <defs>{BRASS}</defs>
  <circle cx="16" cy="16" r="14.2" fill="#2a1c08" fill-opacity=".55"/>
  <circle cx="16" cy="16" r="13" fill="url(#ball)"/>
  <circle cx="16" cy="16" r="13" fill="url(#rimShade)"/>
  <path d="M9.6 12.4a8.4 8.4 0 0 1 6.6-4.6" fill="none" stroke="#fffdf3" stroke-opacity=".9"
        stroke-width="2.1" stroke-linecap="round"/>
  <circle cx="16" cy="16" r="13" fill="none" stroke="#f7e3b4" stroke-opacity=".35" stroke-width=".8"/>
</svg>
"""

# ------------------------------------------------------------- đầu vít
FILES["screw-head.svg"] = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" width="32" height="32">
  <defs>{BRASS}</defs>
  <circle cx="16" cy="16" r="14" fill="#241705" fill-opacity=".5"/>
  <circle cx="16" cy="16" r="12.6" fill="url(#ball)"/>
  <circle cx="16" cy="16" r="12.6" fill="url(#rimShade)"/>
  <path d="M10 16h12" stroke="#4a3413" stroke-opacity=".75" stroke-width="2.4" stroke-linecap="round"/>
  <path d="M10 15.2h12" stroke="#ffeec6" stroke-opacity=".5" stroke-width="1" stroke-linecap="round"/>
</svg>
"""

# ------------------------------------------------------ nẹp góc filigree
FILES["corner-bracket.svg"] = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64">
  <defs>{BRASS}</defs>
  <!-- nẹp chính -->
  <path d="M3 30V10a7 7 0 0 1 7-7h20" fill="none" stroke="url(#brassH)" stroke-width="4"
        stroke-linecap="round"/>
  <path d="M3 30V10a7 7 0 0 1 7-7h20" fill="none" stroke="#4a3413" stroke-opacity=".45"
        stroke-width="6" stroke-linecap="round"/>
  <path d="M3 30V10a7 7 0 0 1 7-7h20" fill="none" stroke="url(#brassH)" stroke-width="3.2"
        stroke-linecap="round"/>
  <!-- filigree xoắn -->
  <path d="M4 44c0-8 6-14 14-14 5 0 9 3.4 9 8 0 3.6-2.8 6.4-6.2 6.4-2.8 0-5-2-5-4.6"
        fill="none" stroke="url(#brassH)" stroke-width="1.9" stroke-linecap="round" opacity=".95"/>
  <path d="M44 4c8 0 14 6 14 14 0 5-3.4 9-8 9-3.6 0-6.4-2.8-6.4-6.2 0-2.8 2-5 4.6-5"
        fill="none" stroke="url(#brassH)" stroke-width="1.9" stroke-linecap="round" opacity=".95"/>
  <!-- đinh tán góc -->
  <circle cx="8" cy="8" r="3.4" fill="url(#ball)"/>
  <circle cx="8" cy="8" r="3.4" fill="none" stroke="#3a2708" stroke-opacity=".5" stroke-width=".8"/>
</svg>
"""

# ------------------------------------------- khung viền (border-image)
# 4 góc 44x44 có nẹp + đinh tán; cạnh giữa là đường kép; tâm trong suốt
FILES["frame-bezel.svg"] = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 132 132" width="132" height="132">
  <defs>{BRASS}</defs>
  <g fill="none" stroke-linejoin="round">
    <!-- khung ngoài -->
    <rect x="2" y="2" width="128" height="128" rx="10" stroke="#4a3413" stroke-opacity=".55" stroke-width="3"/>
    <rect x="3" y="3" width="126" height="126" rx="9" stroke="url(#brassH)" stroke-width="2.2"/>
    <!-- đường khắc trong -->
    <rect x="13" y="13" width="106" height="106" rx="6" stroke="#f7e3b4" stroke-opacity=".28" stroke-width="1.1"/>
    <rect x="16" y="16" width="100" height="100" rx="5" stroke="#2a1c08" stroke-opacity=".35" stroke-width="1.4"/>
  </g>
  <!-- 4 đinh tán ở góc -->
  <g>
    <circle cx="10" cy="10" r="5" fill="url(#ball)"/>
    <circle cx="122" cy="10" r="5" fill="url(#ball)"/>
    <circle cx="10" cy="122" r="5" fill="url(#ball)"/>
    <circle cx="122" cy="122" r="5" fill="url(#ball)"/>
    <circle cx="10" cy="10" r="5" fill="none" stroke="#3a2708" stroke-opacity=".55" stroke-width=".9"/>
    <circle cx="122" cy="10" r="5" fill="none" stroke="#3a2708" stroke-opacity=".55" stroke-width=".9"/>
    <circle cx="10" cy="122" r="5" fill="none" stroke="#3a2708" stroke-opacity=".55" stroke-width=".9"/>
    <circle cx="122" cy="122" r="5" fill="none" stroke="#3a2708" stroke-opacity=".55" stroke-width=".9"/>
  </g>
  <!-- vạch khắc giữa các cạnh -->
  <g stroke="#f7e3b4" stroke-opacity=".22" stroke-width="1.4">
    <path d="M46 10h40M46 122h40M10 46v40M122 46v40"/>
  </g>
</svg>
"""

# --------------------------------------------------- mặt nút kim loại phay
FILES["btn-plate.svg"] = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 64" width="240" height="64"
     preserveAspectRatio="none">
  <defs>
    {BRASS}
    {GRAIN}
    <linearGradient id="sheen" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#fff8e2" stop-opacity=".55"/>
      <stop offset=".42" stop-color="#fff8e2" stop-opacity=".06"/>
      <stop offset="1" stop-color="#2a1c08" stop-opacity=".35"/>
    </linearGradient>
  </defs>
  <!-- thân tấm -->
  <rect x="1.5" y="1.5" width="237" height="61" rx="12" fill="url(#brass)"/>
  <rect x="1.5" y="1.5" width="237" height="61" rx="12" fill="url(#sheen)"/>
  <!-- hạt kim loại -->
  <rect x="1.5" y="1.5" width="237" height="61" rx="12" filter="url(#grain)" opacity=".12"
        style="mix-blend-mode:overlay"/>
  <!-- bevel: sáng trên, tối dưới -->
  <path d="M14 4.2h212" stroke="#fffdf3" stroke-opacity=".75" stroke-width="2" stroke-linecap="round"/>
  <path d="M16 59.4h208" stroke="#3a2708" stroke-opacity=".55" stroke-width="2.4" stroke-linecap="round"/>
  <!-- viền khắc -->
  <rect x="1.5" y="1.5" width="237" height="61" rx="12" fill="none" stroke="#4a3413" stroke-opacity=".6" stroke-width="2"/>
  <rect x="6.5" y="6.5" width="227" height="51" rx="8" fill="none" stroke="#fff8e2" stroke-opacity=".22" stroke-width="1.2"/>
  <rect x="9" y="9" width="222" height="46" rx="6" fill="none" stroke="#2a1c08" stroke-opacity=".22" stroke-width="1.2"/>
</svg>
"""

# ----------------------------------------------------------- tem nhỏ dập
FILES["tag-plate.svg"] = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 40" width="120" height="40"
     preserveAspectRatio="none">
  <defs>
    <linearGradient id="t" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#3a2d16"/>
      <stop offset=".45" stop-color="#241a0a"/>
      <stop offset="1" stop-color="#120c04"/>
    </linearGradient>
    <linearGradient id="te" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#8a6a2f"/>
      <stop offset=".25" stop-color="#f0ce8a"/>
      <stop offset=".75" stop-color="#f0ce8a"/>
      <stop offset="1" stop-color="#8a6a2f"/>
    </linearGradient>
  </defs>
  <rect x="1" y="1" width="118" height="38" rx="7" fill="url(#t)"/>
  <rect x="1" y="1" width="118" height="38" rx="7" fill="none" stroke="url(#te)" stroke-width="1.3" stroke-opacity=".7"/>
  <rect x="4.4" y="4.4" width="111" height="31" rx="5" fill="none" stroke="#f0ce8a" stroke-opacity=".16" stroke-width="1"/>
  <path d="M8 6.4h104" stroke="#f0ce8a" stroke-opacity=".22" stroke-width="1"/>
</svg>
"""

# ------------------------------------------------------ nẹp dải chữ chạy
FILES["marquee-rail.svg"] = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 96 18" width="96" height="18"
     preserveAspectRatio="none">
  <defs>
    <linearGradient id="rail" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#8a6a2f"/>
      <stop offset=".18" stop-color="#f7e3b4"/>
      <stop offset=".42" stop-color="#d8a94b"/>
      <stop offset=".72" stop-color="#b98a35"/>
      <stop offset="1" stop-color="#5a3f1c"/>
    </linearGradient>
    <radialGradient id="rb" cx="34%" cy="28%" r="74%">
      <stop offset="0" stop-color="#fffaf0"/>
      <stop offset=".42" stop-color="#f0ce8a"/>
      <stop offset=".78" stop-color="#b98a35"/>
      <stop offset="1" stop-color="#4b3416"/>
    </radialGradient>
  </defs>
  <!-- thân nẹp: thanh đồng đặc -->
  <rect x="0" y="0" width="96" height="18" fill="url(#rail)"/>
  <!-- rãnh khoét dọc thân nẹp -->
  <rect x="0" y="5.5" width="96" height="7" fill="#241705" fill-opacity=".42"/>
  <rect x="0" y="5.5" width="96" height="1.1" fill="#1a1004" fill-opacity=".55"/>
  <rect x="0" y="11.4" width="96" height="1" fill="#ffeec2" fill-opacity=".45"/>
  <!-- vạch chia trên rãnh -->
  <g stroke="#ffedbd" stroke-opacity=".30" stroke-width="1">
    <path d="M24 6.4v5.2M48 6.4v5.2M72 6.4v5.2"/>
  </g>
  <!-- đinh tán -->
  <circle cx="12" cy="9" r="3.6" fill="url(#rb)"/>
  <circle cx="12" cy="9" r="3.6" fill="none" stroke="#3a2709" stroke-opacity=".5"/>
  <circle cx="60" cy="9" r="3.6" fill="url(#rb)"/>
  <circle cx="60" cy="9" r="3.6" fill="none" stroke="#3a2709" stroke-opacity=".5"/>
  <!-- viền trên / dưới -->
  <rect x="0" y="0" width="96" height="1" fill="#ffeec2" fill-opacity=".5"/>
  <rect x="0" y="17" width="96" height="1" fill="#3a2709" fill-opacity=".6"/>
</svg>
"""

# ------------------------------------------------------------- bánh răng
FILES["gear.svg"] = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 96 96" width="96" height="96">
  <defs>
    <linearGradient id="g" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#f7e3b4"/>
      <stop offset=".5" stop-color="#d8a94b"/>
      <stop offset="1" stop-color="#7d5c24"/>
    </linearGradient>
  </defs>
  <g fill="none" stroke="url(#g)" stroke-width="3" stroke-linejoin="round">
    <circle cx="48" cy="48" r="27"/>
    <circle cx="48" cy="48" r="11"/>
  </g>
  <g fill="url(#g)">
    <g>
      <rect x="44" y="8" width="8" height="12" rx="2"/>
      <rect x="44" y="76" width="8" height="12" rx="2"/>
      <rect x="8" y="44" width="12" height="8" rx="2"/>
      <rect x="76" y="44" width="12" height="8" rx="2"/>
    </g>
    <g transform="rotate(45 48 48)">
      <rect x="44" y="8" width="8" height="12" rx="2"/>
      <rect x="44" y="76" width="8" height="12" rx="2"/>
      <rect x="8" y="44" width="12" height="8" rx="2"/>
      <rect x="76" y="44" width="12" height="8" rx="2"/>
    </g>
  </g>
  <g fill="none" stroke="url(#g)" stroke-width="2" stroke-opacity=".8">
    <path d="M48 21v16M48 59v16M21 48h16M59 48h16"/>
  </g>
  <circle cx="48" cy="48" r="4" fill="#5a3f1c"/>
</svg>
"""


# ---------------------------------------------- vân phay lặp lại (không giãn)
FILES["btn-knurl.svg"] = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 8 64" width="8" height="64"
     preserveAspectRatio="none">
  <rect x="0" y="0" width="1.2" height="64" fill="#2a1c08" fill-opacity=".2"/>
  <rect x="2.6" y="0" width="1" height="64" fill="#fff8e2" fill-opacity=".16"/>
  <rect x="5.2" y="0" width="1.2" height="64" fill="#2a1c08" fill-opacity=".12"/>
</svg>
"""

# ------------------------------------------ mặt nút tối (nút phụ, chip phụ)
FILES["btn-plate-dark.svg"] = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 160 48" width="160" height="48"
     preserveAspectRatio="none">
  <defs>
    <linearGradient id="d" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#22303c"/>
      <stop offset=".45" stop-color="#111b24"/>
      <stop offset="1" stop-color="#070c11"/>
    </linearGradient>
    <linearGradient id="de" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#5a3f1c"/>
      <stop offset=".18" stop-color="#d8a94b"/>
      <stop offset=".5" stop-color="#f0ce8a"/>
      <stop offset=".82" stop-color="#d8a94b"/>
      <stop offset="1" stop-color="#5a3f1c"/>
    </linearGradient>
  </defs>
  <rect x="1" y="1" width="158" height="46" rx="8" fill="url(#d)"/>
  <rect x="1" y="1" width="158" height="46" rx="8" fill="none" stroke="url(#de)" stroke-width="1.4" stroke-opacity=".85"/>
  <path d="M12 4.4h136" stroke="#f0ce8a" stroke-opacity=".28" stroke-width="1.2" stroke-linecap="round"/>
  <path d="M14 43.4h132" stroke="#000" stroke-opacity=".6" stroke-width="1.6" stroke-linecap="round"/>
  <rect x="5" y="5" width="150" height="38" rx="5" fill="none" stroke="#f0ce8a" stroke-opacity=".1" stroke-width="1"/>
</svg>
"""

# ------------------------------------- nẹp góc bản lật 180° (góc dưới phải)
_br = FILES["corner-bracket.svg"]
FILES["corner-bracket-br.svg"] = _br.replace(
    '<g fill="none" stroke-linejoin="round">', '<g fill="none" stroke-linejoin="round" transform="rotate(180 32 32)">'
).replace('<path d="M3 30V10a7 7 0 0 1 7-7h20"', '<path transform="rotate(180 32 32)" d="M3 30V10a7 7 0 0 1 7-7h20"')
# đơn giản hơn: bọc toàn bộ nội dung trong <g rotate>
FILES["corner-bracket-br.svg"] = _br.replace(
    '<defs>', '<g transform="rotate(180 32 32)"><defs>', 1
).replace('</svg>', '</g></svg>')


def main():
    os.makedirs(OUT, exist_ok=True)
    total = 0
    for name, svg in FILES.items():
        path = os.path.join(OUT, name)
        with open(path, "w", encoding="utf-8") as f:
            f.write(svg)
        size = os.path.getsize(path)
        total += size
        print(f"  ✔ {name:22s} {size/1024:5.1f} KB")
    print(f"✔ {len(FILES)} asset đồ hoạ → assets/img/brass/  (tổng {total/1024:.1f} KB)")


if __name__ == "__main__":
    main()
