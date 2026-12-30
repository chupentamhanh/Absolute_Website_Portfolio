#!/usr/bin/env python3
"""
Sinh trang chi tiết dự án + lưới card cho projects.html.

Chạy:
    python3 tools/build-pages.py

Đầu vào : data/projects.json
Đầu ra  : du-an/<slug>.html   (mỗi dự án một trang)
          projects.html        (khối giữa <!--GRID:START--> và <!--GRID:END-->)
"""
import json
import os
import re
import html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data", "projects.json")
OUT_DIR = os.path.join(ROOT, "du-an")
V = "41"  # phiên bản cache-bust cho css/js + ảnh bìa


def vurl(path: str) -> str:
    """Gắn ?v=<V> vào URL ảnh nội bộ để trình duyệt không dùng bản cache cũ."""
    if not path or path.startswith("http") or path.startswith("data:"):
        return path
    return f"{path}{'&' if '?' in path else '?'}v={V}"


def dims(rel_path):
    """Trả về ' width="W" height="H"' đúng tỉ lệ thật của ảnh (tránh méo hình)."""
    try:
        from PIL import Image
        p = os.path.join(ROOT, rel_path)
        with Image.open(p) as im:
            w, h = im.size
        return f' width="{w}" height="{h}"'
    except Exception:
        return ""


def ratio_of(rel_path):
    """Tỉ lệ rộng/cao thật của ảnh; trả 1.6 nếu không đọc được."""
    try:
        from PIL import Image
        with Image.open(os.path.join(ROOT, rel_path)) as im:
            return im.width / im.height
    except Exception:
        return 1.6


def esc(t):
    return html.escape(t, quote=True)


def tags_html(tags, cls="tag"):
    palette = ["mint", "coral", "lilac"]
    out = []
    for i, t in enumerate(tags):
        out.append(f'<span class="{cls} tag--{palette[i % 3]}">{esc(t)}</span>')
    return "\n          ".join(out)


NAV = """<header class="nav">
  <a class="brand" href="../index.html">
    <span class="brand__mark brand__mark--img"><img src="../assets/img/logo.png?v=2" alt="Logo Pen Tools" /></span>
    <span class="brand__text">PHAN THANH TÚ<small>3D Artist</small></span>
  </a>
  <nav class="nav__links" aria-label="Điều hướng chính">
    <a href="../index.html">Trang chủ</a>
    <a href="../projects.html" aria-current="page">Dự án</a>
    <a href="../cv.html">CV</a>
    <a href="../index.html#lien-he">Liên hệ</a>
  </nav>
  <div class="nav__cta">
    <a class="btn btn--primary" href="../cv.html">Xem CV <span class="btn__icon">↗</span></a>
    <button class="burger" aria-label="Mở menu" aria-expanded="false"><span></span></button>
  </div>
</header>"""

FOOTER = """<footer class="footer">
  <div class="wrap">
    <div class="footer__grid">
      <div>
        <a class="brand" href="../index.html">
          <span class="brand__mark brand__mark--img"><img src="../assets/img/logo.png?v=2" alt="Logo Pen Tools" /></span>
          <span class="brand__text">PHAN THANH TÚ<small>3D Artist</small></span>
        </a>
      </div>
      <div class="footer__links">
        <a href="../index.html">Trang chủ</a>
        <a href="../projects.html">Dự án</a>
        <a href="../cv.html">CV</a>
        <a href="mailto:chupentamhanh@gmail.com">Email</a>
      </div>
    </div>
    <div class="footer__bottom">
      <span>© <span data-current-year>2026</span> Phan Thanh Tú</span>
      <span>Hanoi, Vietnam</span>
    </div>
  </div>
</footer>"""


NO = {}


def page(p, prev, nxt):
    n = len(p["gallery"])
    gal = []
    for i, g in enumerate(p["gallery"]):
        # chỉ cho ảnh ngang chiếm cả hàng; ảnh vuông/dọc để nửa hàng cho khỏi phóng to
        panoramic = ratio_of(g["src"]) >= 1.3
        wide = (
            " gal-item--wide"
            if panoramic and (n == 1 or (i == 0 and n >= 3 and n % 2 == 1))
            else ""
        )
        cap = f'\n        <figcaption>{esc(g["caption"])}</figcaption>' if g["caption"] else ""
        gal.append(
            f"""      <figure class="gal-item{wide}">
        <button class="gal-item__btn" data-lightbox-src="../{g["src"]}" data-lightbox-cap="{esc(g["caption"])}" aria-label="Xem lớn: {esc(g["alt"])}">
          <img src="../{g["src"]}" alt="{esc(g["alt"])}" loading="lazy"{dims(g["src"])} />
        </button>{cap}
      </figure>"""
        )
    gallery = "\n".join(gal)

    prose = "\n".join(f"          <p>{esc(x)}</p>" for x in p["body"])

    specs = [
        ("Năm", p["year"]),
        ("Hạng mục", p["catLabel"]),
        ("Phần mềm", " · ".join(p["software"])),
        ("Hình thức", p["form"]),
    ]
    spec_html = "\n".join(
        f'        <div><dt>{esc(k)}</dt><dd>{esc(v)}</dd></div>' for k, v in specs
    )

    pager = []
    if prev:
        pager.append(
            f'    <a class="pager-card" href="{prev["slug"]}.html"><small>← Dự án trước</small><b>{esc(prev["title"])}</b></a>'
        )
    if nxt:
        pager.append(
            f'    <a class="pager-card pager-card--next" href="{nxt["slug"]}.html"><small>Dự án tiếp theo →</small><b>{esc(nxt["title"])}</b></a>'
        )

    model = (p.get("model") or "").strip()
    model_section = ""
    model_script = ""
    if model:
        # poster riêng cho khối 3D (nếu có) để không dùng lại ảnh bìa lần thứ hai
        model_poster = (p.get("modelPoster") or p["cover"]).strip()
        model_note = (p.get("modelNote") or "").strip()
        note_html = f'\n        <p class="m3d__note">{esc(model_note)}</p>' if model_note else ""
        model_section = f"""  <section class="case-model">
    <div class="wrap">
      <div class="m3d" data-m3d
        data-src="../{vurl(model)}"
        data-poster="../{vurl(model_poster)}"
        data-exposure="{p.get("exposure", "1.05")}"
        data-orbit-wide="{p.get("orbit", "25deg 74deg 70%")}"
        data-orbit-narrow="{p.get("orbitNarrow", "25deg 74deg 104%")}">
        <div class="m3d__stage">
          <img class="m3d__poster" src="../{vurl(model_poster)}" alt="{esc(p["title"])} — mô hình 3D"
            width="1200" height="675" loading="lazy" />
          <canvas class="m3d__canvas" aria-label="Mô hình 3D: {esc(p["title"])}"></canvas>
          <p class="m3d__status" aria-live="polite"></p>
        </div>
        <div class="m3d__modes" role="group" aria-label="Chế độ hiển thị mô hình">
          <button type="button" class="m3d__mode is-on" data-mode="textured" aria-pressed="true">
            <i aria-hidden="true">◉</i> Textured</button>
          <button type="button" class="m3d__mode" data-mode="solid" aria-pressed="false">
            <i aria-hidden="true">◍</i> Solid</button>
          <button type="button" class="m3d__mode" data-mode="wire" aria-pressed="false">
            <i aria-hidden="true">⌗</i> Wireframe</button>
        </div>{note_html}
      </div>
    </div>
  </section>"""
        model_script = (
            '<script type="importmap">{"imports":{"three":"../vendor/three/three.module.min.js"}}</script>\n'
            f'<script type="module" src="../assets/js/model-3d.js?v={V}"></script>'
        )

    videos_section = ""
    vids = p.get("videos") or []
    if vids:
        cells = []
        for v in vids:
            cap = (
                f'\n        <figcaption>{esc(v["caption"])}</figcaption>'
                if v.get("caption")
                else ""
            )
            label = esc(v.get("caption") or p["title"])
            full = v.get("mode") == "full"
            if full:
                cells.append(
                    f"""<figure class="vid vid--full vid--{v['ratio'].replace('/', 'x')}" style="--ar:{v['ratio']}">
        <video class="vid__el vid__el--full" poster="../{v['poster']}" data-src="../{v['src']}" controls playsinline preload="none" disablepictureinpicture disableremoteplayback aria-label="{label}"></video>
        <span class="vid__loop" aria-hidden="true">{esc(v.get("badge") or "gốc")}</span>{cap}
      </figure>""")
            else:
                cells.append(
                    f"""<figure class="vid vid--{v['ratio'].replace('/', 'x')}" style="--ar:{v['ratio']}">
        <video class="vid__el" poster="../{v['poster']}" data-src="../{v['src']}" muted loop playsinline preload="none" disablepictureinpicture disableremoteplayback aria-label="{label}"></video>
        <span class="vid__loop" aria-hidden="true">loop</span>{cap}
      </figure>""")
        videos_section = (
            '  <section class="case-gallery case-videos">\n'
            '    <div class="wrap">\n'
            '      <h2 class="case-gallery__title reveal">Chuyển động <span class="mono">('
            + str(len(vids))
            + ')</span></h2>\n'
            '      <div class="vid-grid reveal">\n'
            + chr(10).join(cells)
            + '\n      </div>\n'
            '    </div>\n'
            '  </section>\n\n'
        )

    gallery_section = ""
    if n:
        gallery_section = f"""  <section class="case-gallery">
    <div class="wrap">
      <h2 class="case-gallery__title reveal">Hình ảnh <span class="mono">({n})</span></h2>
      <div class="gal-grid reveal">
{gallery}
      </div>
    </div>
  </section>"""

    return f"""<!DOCTYPE html>
<html lang="vi" class="no-js">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>{esc(p["title"])} — Dự án · Phan Thanh Tú</title>
<meta name="description" content="{esc(p["summary"])}" />
<meta property="og:title" content="{esc(p["title"])} — Phan Thanh Tú" />
<meta property="og:description" content="{esc(p["summary"])}" />
<meta property="og:image" content="https://absoluteportfolio.netlify.app/{esc(vurl(p["cover"]))}" />
<meta property="og:image:width" content="1920" />
<meta property="og:image:height" content="1080" />
<meta property="og:url" content="https://absoluteportfolio.netlify.app/du-an/{p["slug"]}.html" />
<meta property="og:type" content="article" />
<meta property="og:site_name" content="Phan Thanh Tú — 3D Artist" />
<meta name="twitter:card" content="summary_large_image" />
<meta name="twitter:image" content="https://absoluteportfolio.netlify.app/{esc(vurl(p["cover"]))}" />
<link rel="icon" href="../favicon.png?v=2" />
<link rel="apple-touch-icon" href="../apple-touch-icon.png?v=2" />
<script>document.documentElement.className="js";</script>
<link rel="stylesheet" href="../fonts.css?v={V}" />
<link rel="stylesheet" href="../styles.css?v={V}" />
</head>
<body>

{NAV}

<main>
<article class="case">
  <header class="case-head">
    <div class="wrap">
      <a class="case-head__back reveal" href="../projects.html">← Tất cả dự án</a>
      <span class="eyebrow reveal" data-d="1" style="margin-top:22px;display:block">{esc(p["year"])} · {esc(p["catLabel"])}</span>
      <h1 class="h-display case-head__title reveal" data-d="1">{esc(p["title"])}</h1>
      <p class="case-head__intro reveal" data-d="2">{esc(p["intro"])}</p>
      <div class="tags reveal" data-d="3">
          {tags_html(p["tags"])}
      </div>
      <dl class="case-specs reveal" data-d="3">
{spec_html}
      </dl>
    </div>
  </header>

{model_section}

  <figure class="case-cover reveal">
    <div class="wrap">
      <img src="../{vurl(p.get("coverRaw") or p["cover"])}" alt="{esc(p["coverAlt"])}"{dims(p.get("coverRaw") or p["cover"])} />
    </div>
  </figure>

  <section class="case-body">
    <div class="wrap">
      <div class="prose reveal">
{prose}
      </div>
    </div>
  </section>

{videos_section}{gallery_section}

  <nav class="case-pager wrap" aria-label="Điều hướng dự án">
{chr(10).join(pager)}
  </nav>
</article>
</main>

{FOOTER}

<div class="lightbox" id="lightbox" aria-hidden="true" role="dialog" aria-modal="true" aria-label="Xem ảnh lớn">
  <button class="lightbox__close" aria-label="Đóng">✕</button>
  <button class="lightbox__prev" aria-label="Ảnh trước">←</button>
  <button class="lightbox__next" aria-label="Ảnh sau">→</button>
  <img class="lightbox__img" alt="" />
  <p class="lightbox__cap"></p>
</div>

{model_script}
<script src="../app.js?v={V}"></script>
</body>
</html>
"""


SHORT = {
    "Unreal Engine 5": "UE5",
    "Unreal Engine": "UE",
    "Substance 3D Painter": "Substance",
    "Substance Painter": "Substance",
}


def card(p):
    sw = SHORT.get(p["software"][0], p["software"][0])
    meta = " · ".join([p["catLabel"], p["year"], sw])
    return f"""      <a class="proj" href="du-an/{p["slug"]}.html" data-cat="{p["cat"]}" data-title="{esc(p["title"])}">
        <div class="proj__cover">
          <img src="{vurl(p["cover"])}" alt="{esc(p["coverAlt"])}" loading="lazy" />
          <span class="proj__play">▣ Xem dự án</span>
        </div>
        <div class="proj__body">
          <h3 class="proj__title">{esc(p["title"])}</h3>
          <span class="proj__meta">{esc(meta)}</span>
        </div>
      </a>"""


# ---------------------------------------------------------------------------
# #4 — "Spec sheet" thay cho khối đếm số ở trang chủ
# ---------------------------------------------------------------------------
SPEC_ROWS = [
    ("Vai trò", "Environment artist · Character artist · 3D Animator"),
    ("Pipeline", "Blockout → Model/Sculpt → Retopo → UV → Texture → Rig → Layout → Render / real-time"),
    ("Phần mềm chính", "Blender · Unreal Engine 5 · Substance 3D Painter"),
    ("Phụ trợ", "Rhino3D · After Effects · Premiere · Photoshop · Illustrator · Lightroom"),
    ("Loại dự án", "TVC · game asset · YouTube animation · product visualization · fan project"),
    ("Bàn giao", "Model + texture · ảnh render · video clip · file real-time (UE5)"),
    ("Hình thức", "Freelance · outsourcing · in-house — Hà Nội, GMT+7"),
    ("Ngôn ngữ", "Tiếng Việt (bản ngữ) · English (đọc tài liệu, giao tiếp công việc)"),
]


def spec_html():
    rows = "\n".join(
        f"""        <div class="spec__row">
          <dt>{esc(k)}</dt>
          <dd>{esc(v)}</dd>
        </div>"""
        for k, v in SPEC_ROWS
    )
    return rows



# ---------------------------------------------------------------------------
# Dòng thời gian ở trang chủ — mốc nghề + dự án treo theo năm
# ---------------------------------------------------------------------------
# Mỗi mốc: năm -> (công ty, chức danh, ghi chú thời gian, ghi chú phụ)
MILESTONES = [
    ("2026", "Monster Studio", "3D/2D Animator · VFX", "17/10/2025 → nay", "VFX cho TVC & nội dung game"),
    ("2025", "Fan project & thử nghiệm real-time", "Không brief, không hạn", "2025", "Mystery Shack · Mini Golf · Audio visualization"),
    ("2024", "HG Media", "3D Artist", "05/2024 — 05/2025", "Video loop stylized · music visualization"),
    ("2023", "H3T Media / Joy Media", "3D Leader", "02/2023 — 01/2024", "Dẫn team animator, Minecraft animation cho YouTube"),
    ("2022", "Sunrock Studio", "3D Generalist", "03/2022 — 02/2023", "Product visualization · dựng cảnh · render"),
    ("2020", "Đại học Thăng Long", "Truyền thông đa phương tiện", "10/2020 — 10/2023", "Học song song với đi làm"),
    ("2019", "AIOPrint", "Designer", "01/2019 — 12/2019", "Thiết kế in ấn, chuẩn màu trước khi ra xưởng"),
    ("2018", "Absolute Studio", "Bắt đầu làm 3D freelance", "từ 12/2018", "Brief → dựng → ánh sáng → hậu kỳ, một mình"),
]

MAX_PROJ_PER_YEAR = 3


def timeline_html():
    data = json.load(open(DATA, encoding="utf-8"))
    projects = data["projects"]
    by_year = {}
    for p in projects:
        by_year.setdefault(p["year"], []).append(p)

    rows = []
    for year, org, role, when, note in MILESTONES:
        projs = by_year.get(year, [])
        show = projs[:MAX_PROJ_PER_YEAR]
        rest = len(projs) - len(show)
        thumbs = "\n".join(
            f"""            <a class="tl__proj" href="du-an/{p["slug"]}.html">
              <span class="tl__thumb"><img src="{vurl(p["cover"])}" alt="" loading="lazy"{dims(p["cover"])} /></span>
              <b>{esc(p["title"])}</b>
            </a>"""
            for p in show
        )
        more = (
            f'\n            <a class="tl__more" href="projects.html">+{rest} dự án khác →</a>'
            if rest > 0
            else ""
        )
        proj_block = (
            f"""          <div class="tl__projs">
{thumbs}{more}
          </div>"""
            if show
            else ""
        )
        rows.append(
            f"""      <li class="tl reveal">
        <div class="tl__year" aria-hidden="true">{year}</div>
        <div class="tl__body">
          <p class="tl__job"><b>{esc(org)}</b> <span>{esc(role)}</span></p>
          <p class="tl__when"><span class="mono">{esc(when)}</span> — {esc(note)}</p>
{proj_block}
        </div>
      </li>"""
        )
    return "\n".join(rows)



def index_row(p, i):
    """Một dòng trong "sổ dự án" kiểu index (projects.html)."""
    sw = [SHORT.get(x, x) for x in p["software"]][:2]
    soft = " · ".join(sw)
    cap = f'{p["catLabel"]} · {p["year"]} · {soft}'
    return f"""      <a class="idx" href="du-an/{p["slug"]}.html" data-cat="{p["cat"]}" data-title="{esc(p["title"])}"
         data-img="{vurl(p["cover"])}" data-cap="{esc(cap)}">
        <span class="idx__num" aria-hidden="true">{i + 1:02d}</span>
        <span class="idx__thumb"><img src="{vurl(p["cover"])}" alt="" loading="lazy"{dims(p["cover"])} /></span>
        <span class="idx__main">
          <b class="idx__title">{esc(p["title"])}</b>
          <small class="idx__form">{esc(p["form"])}</small>
        </span>
        <span class="idx__cat">{esc(p["catLabel"])}</span>
        <span class="idx__soft">{esc(soft)}</span>
        <span class="idx__year">{esc(p["year"])}</span>
        <span class="idx__go" aria-hidden="true">↗</span>
      </a>"""


def check_copy(projects):
    """Bắt buộc mọi dự án đều có lời mở đầu + mô tả chi tiết.
    Thiếu là dừng build, không cho trang nào ra đời ở dạng nửa vời."""
    problems = []
    for p in projects:
        s = p.get("slug", "?")
        if len(p.get("summary", "").strip()) < 60:
            problems.append(f"{s}: summary quá ngắn ({len(p.get('summary',''))} ký tự)")
        if len(p.get("intro", "").strip()) < 100:
            problems.append(f"{s}: thiếu lời mở đầu (intro cần ≥ 100 ký tự)")
        body = [b for b in p.get("body", []) if b.strip()]
        if len(body) < 2:
            problems.append(f"{s}: mô tả chi tiết cần ≥ 2 đoạn (đang có {len(body)})")
        if any(len(b.strip()) < 80 for b in body):
            problems.append(f"{s}: có đoạn mô tả quá ngắn (< 80 ký tự)")
    if problems:
        raise SystemExit("✘ Copy chưa đạt yêu cầu:\n  - " + "\n  - ".join(problems))
    print(f"✔ copy: {len(projects)}/{len(projects)} dự án có lời mở đầu + "
          f"{min(len(p['body']) for p in projects)}–{max(len(p['body']) for p in projects)} đoạn mô tả")


def main():
    data = json.load(open(DATA, encoding="utf-8"))
    projects = data["projects"]
    check_copy(projects)
    os.makedirs(OUT_DIR, exist_ok=True)

    for i, p in enumerate(projects):
        NO[p["slug"]] = i + 1
    for i, p in enumerate(projects):
        prev = projects[i - 1] if i > 0 else None
        nxt = projects[i + 1] if i + 1 < len(projects) else None
        with open(os.path.join(OUT_DIR, p["slug"] + ".html"), "w", encoding="utf-8") as f:
            f.write(page(p, prev, nxt))

    grid = "\n\n".join(index_row(p, i) for i, p in enumerate(projects))
    proj_path = os.path.join(ROOT, "projects.html")
    src = open(proj_path, encoding="utf-8").read()
    new = re.sub(
        r"(<!--GRID:START-->)(.*?)(<!--GRID:END-->)",
        lambda m: f"{m.group(1)}\n{grid}\n    {m.group(3)}",
        src,
        flags=re.S,
    )
    open(proj_path, "w", encoding="utf-8").write(new)

    # chèn spec sheet + dòng thời gian vào trang chủ
    idx_path = os.path.join(ROOT, "index.html")
    isrc = open(idx_path, encoding="utf-8").read()
    inew = re.sub(
        r"(<!--TIMELINE:START-->)(.*?)(<!--TIMELINE:END-->)",
        lambda m: f"{m.group(1)}\n{timeline_html()}\n      {m.group(3)}",
        isrc,
        flags=re.S,
    )
    inew = re.sub(
        r"(<!--SPEC:START-->)(.*?)(<!--SPEC:END-->)",
        lambda m: f"{m.group(1)}\n{spec_html()}\n      {m.group(3)}",
        inew,
        flags=re.S,
    )
    if inew != isrc:
        open(idx_path, "w", encoding="utf-8").write(inew)
        print("✔ dòng thời gian + spec sheet trong index.html")

    print(f"✔ {len(projects)} trang dự án → du-an/")
    print(f"✔ sổ index trong projects.html")


if __name__ == "__main__":
    main()
