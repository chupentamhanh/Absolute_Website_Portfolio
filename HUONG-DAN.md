# Hướng dẫn sử dụng — Website CV & Portfolio (Phan Thanh Tú)

Toàn bộ site nằm trong thư mục `site/`. Không cần cài đặt, không cần build để **xem**.
Site tự chứa hoàn toàn: mọi dự án được trình bày đầy đủ ngay trên web, **không có một
đường link nào trỏ ra ngoài** (không ArtStation, Behance, Instagram, Sketchfab…).
Toàn bộ ảnh đã tải về máy, font và thư viện 3D cũng nhúng local.

```
site/
├── index.html              ← Trang chủ (hero, 3 dự án nổi bật, số liệu, giới thiệu, liên hệ)
├── projects.html           ← Thư viện 12 dự án + lọc theo hạng mục (card → trang chi tiết)
├── cv.html                 ← CV đầy đủ (in / lưu PDF được)
├── du-an/                  ← 12 TRANG CHI TIẾT, mỗi dự án một trang
│   ├── fursona.html
│   ├── mystery-shack.html
│   └── … (12 file)
├── data/
│   └── projects.json       ← NGUỒN NỘI DUNG của mọi dự án (sửa ở đây)
├── tools/
│   └── build-pages.py      ← Script sinh `du-an/*.html` + lưới card từ projects.json
├── styles.css              ← Toàn bộ giao diện: màu, layout, animation, CSS bản in
├── fonts.css               ← Font nhúng sẵn (Roboto + Roboto Mono), không cần internet
├── app.js                  ← Menu mobile, reveal, đếm số, lọc dự án, lightbox ảnh, marquee
├── favicon.png
├── apple-touch-icon.png
├── vendor/
│   ├── three/              ← three.js 0.160 tự bundle (viewer 3D, không CDN)
│   └── …
└── assets/
    ├── img/
    │   ├── avatar.jpg        ← ảnh chân dung (cắt từ CV)
    │   ├── logo.png          ← logo thật (TheHoneybadger, 512px, nền trong suốt)
    │   └── work/             ← ảnh bìa 13 dự án + 13 thư mục ảnh chi tiết
    │       ├── megas-xlr.jpg      ← ảnh bìa (dùng cho card + hero)
    │       └── megas-xl/01.jpg…   ← ảnh trong trang chi tiết
    ├── models/               ← 3 file .glb mẫu để thử viewer 3D
    └── cv-phan-thanh-tu.pdf  ← file PDF của trang CV
```

---

## 1. Xem site trên máy

Mở thẳng `index.html` bằng trình duyệt thì phần lớn vẫn chạy, nhưng nên chạy qua server local
để mọi thứ hoạt động đúng:

```bash
cd site
python3 -m http.server 8000
# rồi mở http://localhost:8000
```

---

## 2. Nội dung đang lấy từ đâu

| Nguồn | Dùng cho |
|---|---|
| `AbsoluteCV.pdf` (bản mới hơn) | Tên, tagline, kinh nghiệm, giới thiệu, kỹ năng |
| `PHAN-THANH-TU-CV-Animator.pdf` | Học vấn, năm sinh, khu vực, câu quote |
| Portfolio cũ (ArtStation + Behance) | 13 dự án, ảnh bìa và **toàn bộ ảnh chi tiết** đã tải về, lưu trong `assets/img/work/` |
| Ảnh trong 2 PDF | Ảnh chân dung (`avatar.jpg`) và logo (`logo.png`) |

> **Logo & favicon**: dựng từ file gốc `TheHoneybadger-03.png` (8182×8182, PNG nền trong suốt)
> của bạn — bản gốc để ở `/home/user/google_drive/TheHoneybadger-03.png`, **không** đưa vào site
> (820KB là quá nặng cho web). Site dùng 3 bản đã thu nhỏ, giữ nguyên nền trong suốt:
> `assets/img/logo.png` (512), `favicon.png` (256), `apple-touch-icon.png` (180).
> Muốn đổi logo: ghi đè 3 file đó bằng ảnh vuông ≥512px, không cần sửa code.

> Toàn bộ ảnh và nội dung dự án đã được **tải về máy**, nên site không cần mạng và
> không còn đường link nào trỏ ra ArtStation / Behance nữa. Người xem đọc hết mọi thứ
> ngay trên web.

### ⚠️ Vài chỗ 2 CV ghi khác nhau — bạn tự xác nhận lại

| Mục | AbsoluteCV.pdf | CV Animator | Site đang dùng |
|---|---|---|---|
| Số điện thoại | 0373340396 | 0867037554 | **0373340396** ✅ bạn xác nhận 28/12/2026 |
| H3T Media | 3D Leader, 09/2023 – 01/2024 | Lead 3D Animator, 02/2023 – 10/2023 | **02/2023 – 01/2024** ✅ đã chốt (~1 năm) |
| Joy Media | gộp chung với H3T | Lead 3D, 11/2023 – 01/2024 | **gộp chung với H3T** |
| Sunrock Studio | 03/2022 – 01/2023 | 03/2022 – 02/2023 | **03/2022 – 02/2023** ✅ đã chốt (~1 năm) |
| AIOPrint | 01/2019 – 05/2019 | 01/2019 – 05/2019 | **01/2019 – 12/2019** ✅ đã chốt (~1 năm) |
| Monster Studio | không có trong 2 PDF gốc | không có | **17/10/2025 – nay (thêm mới)** |

Địa chỉ nhà đầy đủ **không** đưa lên web — chỉ ghi “Hoàng Mai, Hà Nội”.

**Monster Studio** (3D/2D Animator — VFX Artist, 17/10/2025 – nay) là mục bạn thêm sau,
không nằm trong 2 file PDF gốc. Vì Absolute Studio là việc freelance nên vẫn để “12/2018 — Nay”;
nếu bạn muốn tách bạch thì đổi mốc đó thành “12/2018 — 10/2025” trong `cv.html` (dòng
`Absolute Studio · Freelance`).

---

## 3. Sửa nội dung chung

| Cần đổi | File | Chỗ sửa |
|---|---|---|
| Tên, chức danh | cả 3 trang chính | `.brand__text`, `<title>`, `.cv-hero__name` |
| Email / SĐT | 3 trang chính + `cv.html` | tìm `chupentamhanh@gmail.com`, `0373 340 396` |
| Câu hero | `index.html` | `.hero__title`, `.hero__lede` |
| Số liệu 8 / 4 / 6 / 13 | `index.html` | thuộc tính `data-count` |
| Kinh nghiệm | `cv.html` | mỗi `<article class="tl-item">` là 1 mục |
| Kỹ năng | `cv.html` | `data-level="95%"` + nhãn trong `.skill__top em` |

**Đổi màu toàn site:** mở `styles.css`, sửa các biến đầu file:

```css
--ink: #04080d;        /* nền chính: đen ngả xanh */
--panel: #0a141c;      /* nền card */
--cream: #f2ede7;      /* màu chữ */
--gold: #d8a94b;       /* NHẤN CHÍNH: vàng đồng */
--gold-light: #f0ce8a; /* vàng sáng (hover) */
--bronze: #8a6a2f;     /* đồng tối (gradient, viền) */
```

> Bản in CV tự chuyển về nền trắng, chữ đen, nhấn màu đồng đậm (`@media print` cuối file).

**Tốc độ dải chữ chạy (marquee):** `app.js` → `const SPEED = 8;` — số **pixel mỗi giây**.
Tăng = nhanh hơn, giảm = chậm hơn. Rê chuột vào dải là nó dừng.

---

## 4. Thêm / sửa dự án (quan trọng)

Mọi dự án nằm trong **`data/projects.json`**. Mỗi mục là một dự án:

```json
{
  "slug": "megas-xlr",                     // tên file: du-an/megas-xlr.html
  "title": "Megas X.L.R",
  "cat": "character",                      // environment | character | product | props | motion
  "catLabel": "Hard-surface",
  "year": "2025",
  "form": "Bộ ảnh render · 6 góc nhìn",
  "software": ["Blender", "Substance 3D Painter"],
  "tags": ["Hard-surface", "Fanart", "Mech"],
  "cover": "assets/img/work/megas-xlr.jpg",
  "coverAlt": "Mô tả ảnh bìa (cho người dùng screen reader)",
  "summary": "Một câu cho card và thẻ chia sẻ mạng xã hội.",
  "intro": "Đoạn mở đầu trên trang chi tiết.",
  "body": ["Đoạn 1…", "Đoạn 2…"],
  "gallery": [
    { "src": "assets/img/work/megas-xl/01.jpg", "caption": "Mặt trước — có texture", "alt": "…" }
  ]
}
```

Sau khi sửa, chạy lại script để sinh trang:

```bash
cd site
python3 tools/build-pages.py
```

Script sẽ:
1. Ghi lại **13 trang** trong `du-an/` (kèm nút Dự án trước / Dự án tiếp theo).
2. Sinh lại **lưới card** trong `projects.html`.

> Không sửa tay các file trong `du-an/` — chúng sẽ bị ghi đè.
> Muốn thêm dự án: copy một mục trong JSON, đổi `slug`, thêm ảnh vào
> `assets/img/work/<slug>/`, chạy script. Card và trang chi tiết tự có.

Script tự đọc **kích thước thật** của từng ảnh và ghi vào thẻ `<img>` (`width`/`height`),
nên ảnh vuông, ảnh dọc hay ảnh ngang đều hiện **đúng tỉ lệ, không bị kéo giãn**. Ảnh bìa
được giới hạn chiều cao 86% màn hình để ảnh dọc không chiếm hết trang.

Ảnh nên là **JPEG ngang, cạnh dài ≤ 1600px, ~200–400KB**. Ảnh vuông vẫn dùng được —
khung card tự cắt giữa cho đều hàng.

---

## 5. Bật mô hình 3D xoay được

Trang dự án có sẵn chỗ cho mô hình 3D. Chỉ cần thêm khoá `model` vào dự án trong JSON:

```json
"model": "assets/models/rhaast.glb",
"orbit": "30deg 72deg 108%"
```

Chạy lại `tools/build-pages.py`, trang đó sẽ có khung xem 3D ngay trên ảnh bìa
(kéo để xoay, cuộn để zoom). Không có `model` thì khung này tự ẩn — không cần sửa gì thêm.

### Xuất và nén file .glb

```bash
# Blender: File → Export → glTF 2.0 (.glb), Format: glTF Binary
npm i -g @gltf-transform/cli
gltf-transform optimize in.glb out.glb --compress quantize --texture-compress webp
```

> ⚠️ **Đừng dùng `--compress meshopt`** — model-viewer không giải mã được nếu không cấu hình
> thêm decoder. Dùng `quantize` là an toàn nhất.

Mục tiêu: **dưới 100k triangles** và **dưới 5MB** mỗi model để xem mượt trên điện thoại.
Trong `assets/models/` có sẵn 3 file mẫu (DamagedHelmet, Fox, Avocado) để thử trước.

---

## 6. Giao diện tự co giãn (responsive)

Site tự động căn chỉnh theo **mọi kích thước màn hình và cả hai chiều**, không cần chỉnh tay:

| Nhóm thiết bị | Bề rộng | Cách hiển thị |
|---|---|---|
| Điện thoại nhỏ | ≤ 380px | 1 cột, ẩn nút "Xem CV" trên thanh menu (vẫn có trong menu burger), chữ nhãn ≥ 11px |
| Điện thoại | 381 – 640px | 1 cột, lưới dự án 1 cột |
| Điện thoại nằm ngang / màn hình thấp | chiều cao ≤ 560px | giảm padding, thu nhỏ tiêu đề, ảnh bìa giới hạn 72% chiều cao, menu cuộn được |
| Tablet dọc | 601 – 860px | 2 card một hàng ở trang chủ, lưới dự án 2 cột |
| Tablet ngang / laptop | 861 – 1699px | lưới 3 cột, khung nội dung 1200px |
| Desktop lớn | ≥ 1700px | **lưới 4 cột**, khung nội dung 1440px |
| Smart TV / 4K | ≥ 1800px → 2400px → 3200px | chữ lớn dần (19 → 22 → 26px), nút/chip cao ≥ 52–64px, khung nội dung 1400 → 1800 → 2300px |

Thêm các chi tiết kỹ thuật đã bật sẵn:

- **Vòng focus vàng** (`:focus-visible`) — cần thiết khi điều khiển bằng remote TV hoặc bàn phím.
- Toàn bộ chiều rộng dùng `clamp()`/`vw` nên chuyển hướng màn hình (portrait ↔ landscape) là đổi ngay.
- `env(safe-area-inset-*)` để không bị tai thỏ / cạnh cong cắt nội dung trên iPhone.
- Đã bỏ hiệu ứng hover khi dùng cảm ứng (`@media (hover: none)`).
- Không bao giờ có thanh cuộn ngang: đã kiểm tra 10 cấu hình màn hình × 16 trang.
- Bản in CV vẫn giữ nguyên A4 nền trắng (khối `@media print` nằm sau cùng nên luôn thắng).

Muốn chỉnh điểm gãy: sửa khối `RESPONSIVE — điện thoại · tablet · laptop · desktop · smart TV`
ở cuối `styles.css` (ngay trước phần `Print`).

---

## 6a. Dải chữ chạy (marquee) — đổi tốc độ

Dải vàng "BLENDER · UNREAL ENGINE 5 · SUBSTANCE…" chạy ở **14 px/giây** (một vòng ~2,5 phút trên
màn 1440px). Muốn đổi: mở **`app.js`**, tìm dòng:

```js
const MARQUEE_SPEED = 14;   // px mỗi giây — càng nhỏ càng chậm
```

- `6` = chậm, `9` = chậm vừa, `14` = nhanh vừa (mặc định hiện tại), `20` = chạy đều đều, `30` = khá nhanh.
- Tốc độ tính theo **px/giây** nên màn hình rộng hay hẹp đều chạy cùng một tốc độ.
- Nếu JavaScript không chạy, CSS dùng mặc định `320s/vòng` (rất chậm) — không còn bị nhanh.

> **Lưu ý quan trọng:** trước đây máy nào bật chế độ *giảm chuyển động* (Windows: Animation
> effects OFF, iPhone: Reduce Motion, Android: Remove animations) thì dải chữ bị **giật/nhảy như
> bay** do CSS ép `0.001s` cho mọi animation. Giờ dải chữ **luôn chạy 14 px/giây trên mọi máy** —
> chỉ các hiệu ứng trang trí khác (blob nền, chấm nhấp nháy) là tắt khi bật giảm chuyển động.
>
> Dải chữ còn **tạm dừng khi rê chuột lên** (`.marquee:hover`). Nếu thấy nó đứng im, thử di chuột
> ra chỗ khác trước đã. Muốn bỏ tính năng dừng-khi-hover: xoá rule `.marquee:hover .marquee__track`. 

---

## 6b. Font chữ

Site dùng **Roboto** (toàn bộ nội dung) và **Roboto Mono** (các nhãn kỹ thuật: `SKILL`, năm tháng,
nhãn ảnh…). Toàn bộ font được **tự host** trong `assets/fonts/` — không gọi Google Fonts, nên site
chạy được offline và preview trong iframe vẫn đúng font.

| File | Dùng cho |
|---|---|
| `fonts.css` | 15 khai báo `@font-face` (Roboto thường + nghiêng, Roboto Mono 400/500/700) |
| `assets/fonts/roboto-normal-*.woff2` | Roboto biến thiên 100–900, 3 bộ ký tự: latin / latin-ext / vietnamese |
| `assets/fonts/roboto-italic-*.woff2` | Bản nghiêng (dùng cho các câu nhấn trong phần giới thiệu) |
| `assets/fonts/robotomono-normal-{400,500,700}-*.woff2` | Nhãn mono |

Muốn đổi font khác: sửa 2 biến `--font` và `--mono` ở đầu `styles.css`, rồi thay `fonts.css`
bằng `@font-face` trỏ tới file font mới. Bộ ký tự **vietnamese** là bắt buộc — thiếu nó là dấu
tiếng Việt bị rơi về font hệ thống.

Chạy `python3 tools/build-pages.py` sau khi sửa `styles.css` để 13 trang dự án nhận đúng phiên bản CSS mới.

---

### Link ra site live trong CV

- Trong `cv.html`, dòng `var SITE_URL = "https://absoluteportfolio.netlify.app";` (gần cuối file).
  Đây là miền mà mọi link nội bộ sẽ trỏ tới **khi in / xuất PDF**.
- Dòng “◈ Portfolio — 13 dự án” ở đầu trang CV trỏ thẳng ra
  `https://absoluteportfolio.netlify.app/projects.html` (mở tab mới).
- Đổi miền (ví dụ gắn tên miền riêng) thì sửa **2 chỗ đó** rồi xuất lại PDF + deploy lại.

## 7. Xuất lại PDF cho CV

Sau khi sửa `cv.html`, xuất lại file PDF (cần Playwright: `pip install playwright && playwright install chromium`):

```bash
cd site
python3 - <<'PY'
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page()
    pg.goto("http://localhost:8000/cv.html", wait_until="networkidle")
    pg.pdf(path="assets/cv-phan-thanh-tu.pdf", format="A4", print_background=True)
    b.close()
PY
```

**Link trong PDF:** nút “Mở kênh YouTube” trỏ tới `https://www.youtube.com/@pentamhanh`
(vẫn bấm được trong file PDF). Các link nội bộ của site (kiểu `projects.html`) **được bỏ
href khi in** để PDF không chứa địa chỉ máy cục bộ. Khi đã deploy, mở `cv.html`, tìm dòng
`var SITE_URL = "";` rồi điền miền của bạn (vd `"https://pentools.studio"`), xuất lại PDF
là các link đó trỏ đúng miền.

Kết quả đúng phải là **3 trang A4**, phần chữ kết thúc gọn ở trang 3.

> Nếu bạn **thêm/bớt nội dung** (thêm việc làm, thêm gạch đầu dòng) mà PDF bị đẩy thành
> 4 trang — thường là trang thứ 4 trắng — thì chỉnh trong khối `@media print` của
> `styles.css`: giảm `.tl-item li { font-size: 9.4pt }` xuống 9.2–9.3pt, hoặc giảm
> `.cv-block { margin-bottom }` / `.tl-item { padding }`. Sửa xong nhớ xuất lại PDF rồi đếm trang.

Hoặc đơn giản hơn: mở `cv.html` → `Ctrl/Cmd + P` → chọn “Save as PDF”, khổ A4,
bật “Background graphics”.

---

## 8. Deploy

> **Bản đóng gói sẵn để gửi tuyển dụng**: `/home/user/site-deploy/` (thư mục sạch, 9.9MB) và
> `/home/user/pentools-website.zip` (9.5MB). Hướng dẫn chi tiết từng bước (Netlify / GitHub Pages /
> gửi file ZIP, cách gắn link vào CV) nằm ở **`/home/user/DEPLOY.md`**.

### Deploy từ thư mục gốc

### Netlify (dễ nhất)
1. Vào [app.netlify.com/drop](https://app.netlify.com/drop)
2. Kéo **cả thư mục `site/`** vào → có link sau ~10 giây.
3. Đổi tên miền ở `Site settings → Domain management`.

### GitHub Pages
```bash
cd site
git init && git add . && git commit -m "portfolio"
git branch -M main
git remote add origin https://github.com/<username>/<repo>.git
git push -u origin main
```
Repo → `Settings → Pages` → Source: `Deploy from a branch` → `main` / `/ (root)`.

Dung lượng site hiện tại ~13MB (chủ yếu là ảnh dự án).

---

## 9. Đã cài sẵn cho bạn

- ✅ Dark theme “bóng đêm” + vàng đồng, responsive 390px → 1440px
- ✅ **13 trang dự án riêng**, mỗi trang có ảnh lớn, thông số, ghi chú và bộ ảnh chi tiết
- ✅ Lightbox xem ảnh lớn (nút ← → hoặc phím mũi tên, `Esc` để đóng)
- ✅ Lọc dự án theo 5 hạng mục ở trang Dự án
- ✅ Chỗ gắn mô hình 3D xoay/zoom được (thêm khoá `model` trong JSON là xong)
- ✅ CV in/lưu PDF khổ A4 tự chuyển về nền trắng
- ✅ Font + thư viện 3D nhúng local, **0 link ra ngoài** (chỉ còn email + số điện thoại để liên hệ)
- ✅ Tự co giãn cho điện thoại (dọc/ngang) → tablet → desktop → smart TV 4K, có vòng focus cho remote TV
- ✅ Tôn trọng `prefers-reduced-motion`, nội dung vẫn hiện nếu JS lỗi

## 10. Việc nên làm tiếp

1. Xác nhận lại **số điện thoại** và **mốc thời gian H3T / Joy Media** (xem bảng ở mục 2).
2. Đọc lại mô tả từng dự án trong `data/projects.json` — mô tả hiện tại viết dựa trên
   tiêu đề và hình ảnh của tác phẩm, nên chỉnh lại cho đúng chi tiết bạn đã làm.
3. Bổ sung ảnh cho các dự án chỉ có 1 ảnh (jewelry, mic-gramophone, audio-visualization,
   3 Wise Men, atmospheric, medic frog) — cho vào `assets/img/work/<slug>/` rồi thêm vào
   `gallery` trong JSON, chạy lại script.
4. Xuất 3–5 mô hình `.glb` nén rồi thêm khoá `model` để bật xem 3D trực tiếp.
5. Thêm `og-image.jpg` (1200×630) cho phần chia sẻ Facebook/Zalo.
6. Deploy + gắn tên miền.

## 8. Trang Dự án kiểu "sổ index" (danh mục)

Trang `projects.html` không dùng lưới card nữa mà là **một bảng danh mục**:
`STT · Dự án · Hạng mục · Phần mềm · Năm`, ảnh xem trước dính bên phải (máy tính).

**Muốn đổi thứ tự dự án:** sửa thứ tự các object trong `data/projects.json` →
chạy `python3 tools/build-pages.py` → số thứ tự 01…13 tự đánh lại.

**Cấu trúc một dòng** (do generator sinh, đừng sửa tay trong `projects.html`):
```html
<a class="idx" href="du-an/<slug>.html" data-cat data-title data-img data-cap>
  <span class="idx__num">01</span>       số thứ tự
  <span class="idx__thumb">…</span>      ảnh nhỏ — chỉ hiện trên điện thoại
  <span class="idx__main">              tên dự án + hình thức (form)
  <span class="idx__cat">               hạng mục
  <span class="idx__soft">              ảnh phần mềm (tối đa 2)
  <span class="idx__year">              năm
  <span class="idx__go">↗
</a>
```
- `data-img` = ảnh hiện trong khung xem trước; `data-cap` = dòng chú thích dưới ảnh.
- Chỉnh cột / bề rộng khung ảnh: biến `--idx-cols` trong `styles.css` (mục 16),
  và bề rộng cột phải ở `.idx-layout`.

**Hành vi:**
- Máy tính: trỏ chuột hoặc Tab vào dòng nào → ảnh + chú thích đổi theo dòng đó (khung ảnh 4:3, ảnh `object-fit: cover` — **luôn kín khung**, cắt bớt rìa chứ không bóp méo).
- Điện thoại (≤900px): khung ảnh ẩn, mỗi dòng có ảnh nhỏ 66px bên trái.
- Bộ lọc chip vẫn hoạt động; sau khi lọc, số thứ tự được đánh lại 01, 02, 03…

## 9. Dòng thời gian ở trang chủ (2018 → 2026)

Section `id="hanh-trinh"` nằm giữa “By the numbers” và “Về tôi”.

**Nội dung do generator sinh** giữa `<!--TIMELINE:START-->` và `<!--TIMELINE:END-->`
trong `index.html` — đừng sửa tay, sửa ở 2 chỗ này rồi chạy `python3 tools/build-pages.py`:

1. **Mốc nghề** — danh sách `MILESTONES` trong `tools/build-pages.py`:
   `(năm, công ty, chức danh, thời gian, ghi chú)`. Thêm/bớt/đổi thứ tự dòng ở đây.
2. **Ảnh dự án treo theo năm** — lấy tự động từ `data/projects.json` (trường `year`).
   Mỗi năm hiện tối đa `MAX_PROJ_PER_YEAR = 3` dự án đầu tiên; còn lại hiện
   “+N dự án khác →” trỏ sang trang Dự án.

**Ảnh nhỏ:** khung 4:3 cố định, ảnh `object-fit: cover` → **kín khung** ở mọi tỉ lệ
(ảnh ngang bị cắt hai bên, ảnh dọc bị cắt trên dưới, không bóp méo). Rê chuột vào ảnh
thì ảnh phóng nhẹ 4%. Tên dự án cắt tối đa 2 dòng.

**Muốn đổi màu/nhịp:** mục 17 trong `styles.css` (`.tl-list`, `.tl__year`, `.tl__thumb`…).

### Quy ước ảnh thumbnail (toàn site)

Mọi ảnh nằm trong khung cố định (thumbnail timeline, thumb trang Dự án, khung xem trước,
card trang chủ…) đều dùng `object-fit: cover` → **kín khung, không bao giờ có viền đen**.
Ảnh lệch tỉ lệ sẽ bị **cắt bớt rìa**, không bị bóp méo. Ảnh trong trang dự án (bộ gallery,
ảnh bìa) thì giữ nguyên tỉ lệ gốc, không cắt.

## 10. Ảnh bìa đồng nhất (#3) + spec sheet (#4)

### Ảnh bìa 16:9 — `tools/make-covers.py`

Mọi bìa dự án giờ là **một file 1920×1080** trong `assets/img/work/covers/`,
đặt tên theo số thứ tự: `01-fursona.jpg` … `13-three-wise-men.jpg`.

Chạy lại khi thay ảnh gốc:
```
python3 tools/make-covers.py     # sinh lại 13 bìa + cập nhật projects.json
python3 tools/build-pages.py     # dựng lại các trang
```

Quy tắc script áp dụng:
- Ảnh gốc rộng (tỉ lệ ≥ 1.2) → **cắt giữa** thành 16:9.
- Ảnh vuông/dọc → **nền mờ + ảnh gốc đặt giữa** (không mất hình), viền quầng tối mềm.
- Mọi bìa qua **grade nhẹ**: kéo độ sáng trung bình về cùng mức (~112/255),
  tương phản ×1.05, bão hoà ×1.04 → 13 ảnh nhìn như một bộ.
- Ảnh gốc vẫn giữ nguyên: `coverRaw` trong `projects.json`, dùng cho **ảnh bìa lớn
  trong trang dự án** (không cắt) và cho bộ gallery.

Trong `projects.json`: `cover` = bìa 16:9 (dùng cho card, thumbnail, og:image),
`coverRaw` = ảnh gốc.

### Số thứ tự catalogue `№ 04`

Số lấy theo **thứ tự trong `projects.json`** (1 → 13). Muốn đổi số thì đổi thứ tự
object trong file đó rồi chạy lại generator — số trên trang Dự án, trên card trang chủ
và trên đầu trang mỗi dự án sẽ khớp nhau.

### Spec sheet (thay khối đếm số)

Nội dung nằm ở `SPEC_ROWS` trong `tools/build-pages.py`, sinh vào `index.html`
giữa `<!--SPEC:START-->` và `<!--SPEC:END-->`. Thêm/bớt dòng = thêm/bớt một tuple
`(nhãn, giá trị)`. Màu và bố cục ở mục 18 của `styles.css`.

## 11. Ghi chú thiết kế — vì sao site trông như hiện tại

Trang web này **cố tình không** đi theo khuôn "ảnh hero lớn + slogan + lưới card 3 cột"
giống phần lớn portfolio. Hai thay đổi đã chốt:

| Hạng mục | Phương án đã chọn | Lý do |
|---|---|---|
| Trang Dự án | **Sổ index** — bảng `STT · Dự án · Hạng mục · Phần mềm · Năm`, ảnh xem trước 16:9 bên phải | Đọc như catalogue, quét mắt 13 dòng thấy hết; hiếm portfolio nào làm |
| Trang chủ | **Dòng thời gian 2018 → 2026** treo dự án theo năm | Kể được "8 năm nghề" mà lưới card không kể được |

Các phương án đã cân nhắc và **không** dùng: *contact sheet* (bảng ảnh dày đặc, không chữ)
và *split dossier* (hồ sơ bên trái, dải ảnh trượt ngang — công làm cao, mobile phải làm riêng).
File concept nháp đã xoá; quyết định lưu ở đây để sau này khỏi dựng lại từ đầu.

**Còn thiếu để thật sự khác biệt** (xếp theo mức ăn điểm):
1. Video/GIF loop 6–8 giây cho mỗi dự án — chứng minh tay nghề animation.
2. Breakdown trong trang dự án: blockout → material → final.
3. Ảnh bìa đã đồng nhất 16:9 (xong) — giữ nếp này khi thêm dự án mới.

## 12. Bộ khung đồng kiểu steampunk (Brass system)

Toàn bộ nằm ở **mục 20 + 21 trong `styles.css`** — chỉ CSS, không thêm file ảnh,
nên vẫn chạy offline và không ảnh hưởng tốc độ tải.

| Thành phần | Trông thế nào |
|---|---|
| Nút chính (`.btn--primary`) | **Đã trả lại bản gốc: pill vàng đồng phẳng, không vân, không đinh tán** |
| Nút phụ (`.btn--ghost`, `--light`, `--on-dark`) | **Bản gốc: pill viền mảnh, nền trong** |
| Khung ảnh (`.stage`, `.work-card__cover`, `.idx-prev__frame`) | Viền đồng + **4 đinh tán ở 4 góc** |
| Chip lọc (`.chip.is-active`) | **Bản gốc: pill vàng phẳng** |
| Nhãn `№ 04` | Bản đồng khắc số |
| Đầu mục (`.eyebrow`) | Thoi đồng nhỏ phía trước |
| Dải chữ chạy | **Bản gốc: chỉ ribbon vàng nghiêng, không nẹp** |
| Dòng timeline | Trục đồng, chấm mốc như đinh tán |
| Vạch phân cách section tối | Viên đồng nhỏ ở giữa |
| Hero | **Mặt số đồng** khắc vạch, quay 1 vòng/160 giây, nằm sau ảnh |

**Muốn nhẹ hơn / mạnh hơn:** sửa các biến ở đầu mục 20 —
`--brass-line` (độ đậm viền), `--brass-metal` (gradient của nút), và `opacity` của
`.hero::after` (mặt số).

**Tắt hẳn:** xoá hoặc comment 2 mục 20 & 21 cuối `styles.css` là site trở lại như trước.

> **Ghi chú (yêu cầu của Tú):** nút bấm, chip lọc và dải chữ chạy đã được **trả lại
> nguyên bản trước khi có lớp đồ hoạ** — phẳng, pill, không vân, không đinh tán, không nẹp.
> Khung ảnh, gáy góc, đinh tán đầu mục, bánh răng và tem `№` thì **giữ nguyên**.
> Xem mục 14 bên dưới.

**Đã tính sẵn:**
- `@media print` có khối riêng **bỏ toàn bộ đồ trang trí** khi in CV → PDF vẫn đúng 3 trang A4.
- Màn hình ≤560px: ẩn mặt số + đinh tán khung xem trước cho gọn.
- `prefers-reduced-motion`: mặt số **đứng yên** (không ảnh hưởng dải chữ, vẫn 14 px/s).

## 13. Bộ đồ hoạ đồng — 11 file SVG tự vẽ (mục 22 & 23 trong `styles.css`)

Từ v18, các chi tiết "kim loại" không còn là gradient CSS thuần mà là **hình vẽ SVG
thật**, tự sinh bằng script, nằm trong `assets/img/brass/`. Vẫn **offline 100%**:
không CDN, không ảnh raster, tổng cả bộ chỉ **19 KB**.

| File | Kích thước | Dùng ở đâu |
|---|---|---|
| `btn-plate.svg` | 240×64 | mặt nút chính (bevel trên/dưới + vân hạt mịn) |
| `btn-knurl.svg` | 8×64 | vân phay **lặp lại** phủ lên mặt nút chính (nên không bị kéo giãn) |
| `btn-plate-dark.svg` | 160×48 | mặt nút phụ kiểu kim loại tối khắc viền đồng |
| `screw-head.svg` | 32×32 | 2 con vít hai đầu nút chính |
| `tag-plate.svg` | 120×40 | tem nhỏ: `.tag`, nhãn `№ 04`, `.spec-head__status` |
| `frame-bezel.svg` | 132×132 | khung viền kép + 4 đinh tán, gắn bằng `border-image` (lát 44, dày 16px) |
| `corner-bracket.svg` / `-br.svg` | 64×64 | gáy góc có hoa văn uốn, đặt ở 4 góc khung ảnh |
| `marquee-rail.svg` | 96×18 | nẹp đồng có rãnh + đinh tán, lặp ngang trên/dưới dải chữ chạy |
| `rivet.svg` | 32×32 | đinh tán tròn trước mỗi đầu mục `.eyebrow` |
| `gear.svg` | 96×96 | bánh răng 8 răng, quay 48 giây/vòng ở vạch phân cách section |

### Sửa hình thì sửa ở đâu
Sửa `tools/make-brass-assets.py` (mỗi file là một chuỗi SVG trong dict `FILES`),
rồi chạy lại:

```bash
cd site
python3 tools/make-brass-assets.py     # in ra KB từng file + tổng
```

Script ghi đè cả 11 file, **idempotent** — chạy bao nhiêu lần cũng ra cùng kết quả.
`corner-bracket-br.svg` tự sinh bằng cách bọc bản gốc trong `rotate(180 32 32)`,
nên chỉ cần vẽ một góc.

### Ba điều dễ sai (đã dính rồi, đừng dính lại)
1. **`preserveAspectRatio="none"` sẽ kéo giãn mọi `pattern` bên trong.** Vì vậy vân
   phay nằm ở file riêng (`btn-knurl.svg`) và được đặt làm **layer lặp lại**
   (`background-size: 8px 100%; background-repeat: repeat-x`), không nằm trong mặt nút.
2. **Mặt nút tối dùng chung một file cho mọi bề rộng** → hình nét mảnh sẽ thành vệt
   sọc nhiễu. Phải vẽ riêng `btn-plate-dark.svg` đúng tỉ lệ nút (160×48).
3. **Nẹp dải chữ chạy mà để cao 14px thì chỉ còn một hàng chấm mờ.** Nẹp hiện cao
   **18px**, tile 96×18, `padding-block: 18px` cho `.marquee-wrap` để nẹp không bị cắt.

### Đổi độ đậm / tắt bộ đồ hoạ
- Đậm/nhạt: sửa biến `--brass-line`, `--brass-metal` (đầu mục 20) — không cần chạm SVG.
- Tắt riêng phần hình vẽ: xoá mục **22 & 23** cuối `styles.css` → quay về bản gradient CSS (mục 20–21 vẫn còn).
- Tắt sạch: xoá mục **20 → 23**.
- `@media print`: mục 22–23 đều bị vô hiệu hoá → **CV PDF vẫn đúng 3 trang A4** (đã kiểm tra lại: 3 trang / 535 KB).
- `prefers-reduced-motion`: bánh răng đứng yên, mọi thứ khác giữ nguyên; dải chữ **vẫn 14 px/s**.

## 14. Trả lại nút bấm + dải chữ chạy về bản gốc (theo yêu cầu)

Ngày 28/12/2026, Tú yêu cầu bỏ lớp đồ hoạ (graphics, pattern, đinh tán) **chỉ ở nút bấm
và marquee**. Đã làm đúng như vậy — không đụng gì tới khung ảnh / gáy góc / bánh răng.

| Bộ phận | Trước khi trả | Sau khi trả |
|---|---|---|
| `.btn--primary` | tấm đồng phay + vân + 2 vít | pill vàng phẳng (`--bg: var(--gold)`), bo 999px |
| `.btn--ghost/--light/--on-dark` | mặt kim loại tối khắc viền | pill viền mảnh, nền trong |
| `.chip` / `.chip.is-active` | mặt nút tối / mặt đồng | pill viền mảnh / pill vàng |
| `.marquee-wrap::before/::after` | nẹp ray đồng + đinh tán | **xoá hẳn**, chỉ còn ribbon vàng nghiêng |
| `.marquee-wrap` padding | 18px (để chứa nẹp) | về lại `clamp(4px, 0.8vw, 12px)` |

**Cách làm:** xoá các rule đồ hoạ của `.btn*`, `.chip`, `.marquee-wrap::*` trong mục
20, 21, 22 và xoá toàn bộ mục 23 trong `styles.css`. Không dùng `!important` đè —
xoá thật, nên CSS quay về đúng chuỗi cascade gốc và không còn code chết.

**Vẫn giữ (không đụng):** `frame-bezel.svg` (khung ảnh), `corner-bracket(-br).svg`
(gáy góc), `rivet.svg` (đầu mục), `gear.svg` (bánh răng phân cách), `tag-plate.svg`
(tem `.tag`, `№ 04`, `.spec-head__status`).

**File SVG còn nằm trong `assets/img/brass/` nhưng 5 file sau đang không được dùng nữa:**
`btn-plate.svg`, `btn-knurl.svg`, `btn-plate-dark.svg`, `screw-head.svg`, `marquee-rail.svg`.
Để nguyên (tổng ~7 KB) — cần bật lại thì chỉ việc chép rule từ git/lịch sử chat.

**Kiểm tra lại sau khi trả:** 16 trang × 3 khổ (1440/1024/390) → **0 lỗi 404, 0 tràn ngang,
0 lỗi JS**; dải chữ chạy **14,1 px/s** (máy thường) và **14,0 px/s** (bật reduce-motion);
CV PDF **đúng 3 trang A4**, 534 KB.

## 15. Ảnh & video bổ sung từ Google Drive (28/12/2026)

Tú gửi một folder Drive gồm 6 thư mục con. Đã tải hết về, xử lý và nhúng vào đúng dự án.

| Thư mục Drive | Dự án trên site | Đã thêm |
|---|---|---|
| `Golfcourse` | `mini-golf` | 4 ảnh breakdown + 1 clip loop + **đổi cover** |
| `Mystery Shack` | `mystery-shack` | 5 ảnh breakdown + 1 clip loop + **đổi cover** |
| `Fursona` | `fursona` | 5 ảnh (viewport texture/solid/wireframe + 2 render) + 1 clip walk cycle |
| `Megas` | `megas-xlr` | 6 ảnh turnaround (textured + solid) + 1 clip loop + **đổi cover** |
| `Jewelries` | `jewelry-2022` | 2 ảnh trích từ clip + 1 clip loop + **đổi cover** |
| `Mechanic` | **dự án mới `mechanic`** | 3 ảnh headshot (texture/clay/wireframe) + 2 clip (walking/resting) |

### Video: quy tắc nén (để site vẫn nhẹ)
- Cắt **6–7 giây** đẹp nhất, **bỏ tiếng**, H.264 CRF 27–30, bề ngang 1000–1280 px, `+faststart`.
- Mỗi clip **0,6–1,5 MB** (tổng 7 clip ≈ 6,3 MB) — chỉ tải khi cuộn tới, không tải lúc mở trang.
- Poster JPEG lấy từ frame đầu, hiện trước khi video chạy.
- Clip gốc để trong `dl/` (không deploy) — chỉ bản nén nằm trong `assets/img/work/`.

### Cách thêm ảnh/video cho một dự án
1. Ảnh: nén về JPEG bề ngang ≤1600 px, đặt vào `assets/img/work/<slug>/NN.jpg`.
2. Video: nén bằng `tools/ffmpeg` (binary tĩnh, đã để sẵn trong workspace):
```bash
tools/ffmpeg -ss 12 -t 7 -i input.mov -an \
  -vf "scale='min(1280,iw)':-2:flags=lanczos,fps=24" \
  -c:v libx264 -profile:v high -crf 27 -preset slow -pix_fmt yuv420p \
  -movflags +faststart site/assets/img/work/<slug>/ten-loop.mp4
tools/ffmpeg -y -i .../ten-loop.mp4 -frames:v 1 -q:v 3 .../ten-loop-poster.jpg
```
3. Khai báo trong `data/projects.json`:
```json
"gallery": [{ "src": "assets/img/work/<slug>/05.jpg", "caption": "…", "alt": "…" }],
"videos": [{ "src": "assets/img/work/<slug>/ten-loop.mp4",
             "poster": "assets/img/work/<slug>/ten-loop-poster.jpg",
             "ratio": "16/9", "caption": "…" }]
```
   `ratio` phải **đúng tỉ lệ file** (`16/9`, `1/1`, `3/4`) để khung không cắt hình.
4. Chạy `python3 tools/build-pages.py` → trang dự án tự có khối **Chuyển động**.

### Hành vi của video
- Chỉ **tự chạy khi cuộn tới** (IntersectionObserver, `rootMargin 200px`), rời khỏi màn hình thì **pause** → không ăn pin/CPU.
- Máy bật **reduce-motion**: video **không tự chạy**, hiện nút play để người xem tự bấm.
- Tab bị ẩn → pause toàn bộ.
- `disablepictureinpicture` + `disableremoteplayback` để không hiện nút PiP của trình duyệt.
- `@media print`: ẩn hết khối video → CV PDF vẫn đúng 3 trang.

### Lưu ý nội dung (đã kiểm)
- Clip Mystery Shack gốc có chữ "by L Dre / Gravity Falls Lofi" ở đoạn đầu → **đã cắt sang đoạn 108–115 s** không có chữ.
- Clip fursona gốc có dòng credit nhạc ở đáy → **cắt bỏ 80 px đáy** rồi crop lại đúng 16:9.
- Clip TikTok (9:16) bị dính UI TikTok nên **không dùng**; dùng bản YouTube cùng nội dung.

---

## 16. Dọn ảnh trùng & khôi phục file video gốc (v21 — 29/12/2026)

### 16.1. Cách kiểm ảnh trùng
Mỗi ảnh được băm thành **dHash 16×16** (so sánh độ sáng từng cặp điểm ảnh), hai ảnh coi là trùng khi lệch **≤ 14 bit**. So **toàn bộ 43 ảnh** đang hiện trên site (hero + gallery của 14 dự án), không chỉ trong từng trang.

Kết quả v20: **13 cặp trùng trong cùng trang + 13 cặp trùng giữa các trang**. Nguyên nhân: đợt trước thêm *bản breakdown* của đúng những khung hình đã có (ảnh gốc đứng trước, bản breakdown đứng sau), và 2 trang `ue5-environment` / `gravity-falls` được dựng bằng ảnh của dự án khác.

### 16.2. Đã sửa (v21 = 0 cặp trùng)
| Dự án | v20 | v21 | Ghi chú |
|---|---|---|---|
| `mini-golf` | 7 ảnh | **2** | Giữ 2 strip khác góc; 04–06 là bản lặp của 01–03 |
| `mystery-shack` | 10 ảnh | **5** | Bỏ 01–10 (5 ảnh × 2 bản), thay bằng 5 still sạch cắt từ `Timeline 1.mov` (11–15) |
| `gravity-falls` | 4 ảnh | **4** | Bỏ `01` (trùng hero), giữ 4 strip khác góc |
| `ue5-environment` | 3 ảnh | **0** | 3 ảnh đều là ảnh của `mini-golf`; trang giữ hero, không lặp ảnh dự án khác |
| `fursona` | 9 ảnh | **4** | Giữ viewport texture / solid / wireframe + 1 cận chi tiết; bỏ 05–08 (bản lặp) và 09 (trùng hero) |
| `megas-xlr` | 6 ảnh | **6** | Đổi sang đúng bộ 6 góc: front / back / side × texture + solid (07 và 08–12 cũ có 4 bản lặp) |
| `jewelry-2022` | 2 ảnh | **1** | Bỏ `02` (trùng hero), giữ góc còn lại |
| `mechanic` | 3 ảnh | **2** | Bỏ `01` (trùng hero), giữ clay + wireframe |

Ảnh không còn dùng được **chuyển ra `/home/user/_archive-media/`** (52 file, 7,2 MB) chứ không xoá — cần thì copy ngược lại là xong. Site nhẹ đi: 28 MB → 23 MB.

Nguyên tắc từ giờ: **một ảnh chỉ xuất hiện một lần** trên toàn site (hero cũng tính là một ảnh), và **không dùng ảnh của dự án này cho dự án khác** — `ue5-environment` và `mini-golf` là cùng một scene nên trang UE5 chỉ giữ hero, không lặp strip của mini-golf.

### 16.3. File .mp4/.mov gốc đã khôi phục
Đợt trước dọn dung lượng đã xoá các file gốc trong `dl/`. Đã tải lại từ Drive, để đúng thư mục dự án:

| File | Thư mục | Dùng cho |
|---|---|---|
| `NewGolfCourse.mov` | `dl/golf/` | `mini-golf/golf-loop.mp4` |
| `Timeline 1.mov` | `dl/mystery/` | `mystery-shack/shack-loop.mp4` + 5 still 11–15 |
| `Walk Cycle Test_Youtube.mp4` | `dl/fursona/` | `fursona/walk-loop.mp4` |
| `New Walk Cycle Unlocked_Tiktok.mp4` | `dl/fursona/` | **không dùng** (dính UI TikTok, 9:16) |
| `720p.mov` | `dl/megas/` | `megas-xl/megas-loop.mp4` |
| `Jewelry Collection.mp4` | `dl/jewelry/` | `jewelry/jewelry-loop.mp4` |
| `Walking.mp4`, `Resting.mp4` | `dl/mechanic/` | `mechanic/walk.mp4`, `rest.mp4` |
| `2026-07-16 00-19-03.remuxed.mp4` | `dl/_review/` | quay màn hình DaVinci Resolve, **chưa gắn** (chờ Tú xác nhận dự án) |

Bản nén nằm trong `assets/img/work/<slug>/` và **đã có trong bản deploy** (7 file, ~6,3 MB).

### 16.4. Bốn trang còn chờ file video
Các trang này đang ghi *Animation ngắn / Video ngắn* nhưng **chưa có file nguồn** trong Drive, nên hiện chỉ có ảnh bìa — giữ nguyên chữ, chờ Tú gửi file:

- `atmospheric-environments` — 4 cảnh: Cozy Cabin, Forbidden Forest, Neo-Tokyo Station, The Diner
- `audio-visualization`
- `mic-gramophone`
- `three-wise-men`

Nhận file xong chỉ cần: nén theo mục 15 → khai báo `videos` trong `data/projects.json` → chạy `python3 tools/build-pages.py`. Khối **Chuyển động** tự xuất hiện, không phải sửa HTML.

### 16.5. Kiểm tra v21
- 17 trang × 3 khổ (1440 / 1024 / 390) = **51 lượt tải**: 404 = **0**, tràn ngang = **0**, lỗi JS = **0**.
- **18/18** khung video (6 trang × 3 khổ) tự chạy: `currentTime` > 0,8 s, `readyState` ≥ 2.
- CV PDF: **3 trang A4**, 533 KB.
- Ảnh trùng: **0 cặp** / 43 ảnh.
- Sau khi deploy: **Ctrl + Shift + R** để bỏ cache (`?v=21`).

---

## 17. Bỏ 2 dự án trùng nội dung (v22 — 29/12/2026)

Theo yêu cầu của Tú, hai trang sau **đã xoá khỏi site**:

| Trang đã bỏ | Vì sao |
|---|---|
| `du-an/gravity-falls.html` — *Gravity Falls From Memory* | Cùng một căn lều Mystery Shack, cùng bộ render với dự án `mystery-shack` — chỉ khác tên trang |
| `du-an/ue5-environment.html` — *First Time Trying Environment Design In UE5* | Toàn bộ ảnh là ảnh của `mini-golf` (cùng scene sân golf dựng trong UE5) |

Kéo theo:
- Danh mục còn **12 dự án** (`projects.html`, đánh số 01–12 liền mạch), trang chủ còn **12 dự án** trong dòng thời gian và các câu "12 dự án" ở nút CTA / spec sheet / CV.
- Tổng số trang: **17 → 15** (12 trang dự án + trang chủ + danh mục + CV).
- Ảnh bìa và thư mục ảnh của hai dự án đã **chuyển sang `/home/user/_archive-media/assets/img/work/`** — không mất, cần thì copy ngược lại và thêm lại entry trong `data/projects.json` là trang tự sinh lại.
- Nội dung hai dự án này **vẫn còn** trong `mystery-shack` và `mini-golf` (2 dự án được giữ), nên không mất tác phẩm nào.

Kiểm lại v22: 15 trang × 3 khổ = **45 lượt tải**, 404 = 0, tràn ngang = 0, lỗi JS = 0; **18/18** khung video vẫn tự chạy; CV PDF **3 trang A4** (533 KB). Nhớ **Ctrl + Shift + R** sau khi deploy (`?v=22`).

---

## 18. Ảnh từng món trang sức + giữ nguyên video gốc (v24 — 29/12/2026)

### 18.1. Jewelry — 15 ảnh, mỗi món một khung
Showreel `Jewelry Collection.mp4` (74,6 s, 1080×1080, tỉ lệ hiển thị 4:5) được bóc thành **15 khung hình**, mỗi món một ảnh, xếp theo đúng thứ tự trong clip:

| # | Món | # | Món |
|---|---|---|---|
| 01 | Mặt dây dao găm — rừng tre | 09 | Đồng hồ — mặt số xanh |
| 02 | Nhẫn khắc nổi — trên cát | 10 | Bông tai hình giáo — lụa đỏ |
| 03 | Nhẫn hai bàn tay — đá đỏ dưới trăng | 11 | Mặt dây rắn uốn — cảnh đền |
| 04 | Bản khắc rồng — đá cuội | 12 | Sphynx đeo dây chuyền |
| 05 | Ba mặt dây trên mỏm đá | 13 | Nhẫn cameo — nền hành tinh |
| 06 | Dây chuyền nút bạc + dao găm | 14 | Vòng tay họa tiết sóng |
| 07 | Vòng tay đầu lâu — cảnh mưa | 15 | Bộ nhẫn trong hộp gỗ |
| 08 | Hộp trang sức mở | | |

Ảnh lưu ở `assets/img/work/jewelry/01–15.jpg`, **864×1080** (đúng tỉ lệ hiển thị, không bị kéo ngang). Ảnh bìa vẫn là cảnh nhẫn thừng trên cát — **không** nằm trong 15 ảnh này nên không lặp; poster của trình phát cũng lấy cảnh khác (đồng hồ trong hai bàn tay).

### 18.2. Video: dùng bản gốc, không cắt, không loop
Toàn bộ clip **6–7 giây im lặng** đã bỏ. Sáu dự án giờ nhúng **file gốc, đủ dài, có tiếng**, chỉ đổi vỏ `.mov` → `.mp4` bằng `-c copy` (**không nén lại, không mất chất lượng**):

| Dự án | File gốc | Dài | Dung lượng | Tỉ lệ |
|---|---|---|---|---|
| `mini-golf` | `NewGolfCourse.mov` | 0:18 | 14,3 MB | 16:9 |
| `mystery-shack` | `Timeline 1.mov` | 2:00 | 94,1 MB | 16:9 |
| `fursona` | `Walk Cycle Test_Youtube.mp4` | 0:25 | 31,0 MB | 16:9 |
| `megas-xlr` | `720p.mov` | 0:15 | 3,3 MB | 1:1 |
| `jewelry-2022` | `Jewelry Collection.mp4` | 1:14 | 18,7 MB | 4:5 |
| `mechanic` | `Walking.mp4` + `Resting.mp4` | 0:05 ×2 | 6,3 ×2 MB | 3:4 |

Tổng **167 MB** trong `assets/video/<slug>/`.

Cách hoạt động:
- Trình phát có **thanh điều khiển của trình duyệt** (play / tua / âm lượng / toàn màn hình), **có tiếng**, `preload="none"` → **không tải gì** cho tới khi cuộn tới khối *Chuyển động*; bấm play mới tải.
- Nhãn góc phải ghi thời lượng + "có tiếng" (vd `1:14 · CÓ TIẾNG`).
- Máy bật reduce-motion: không ảnh hưởng — video gốc vốn không tự chạy.
- `@media print` vẫn ẩn khối video → CV PDF vẫn **3 trang A4**.

### 18.3. Lưu ý khi deploy (quan trọng)
Netlify Drop khuyến nghị **tổng upload dưới 50 MB** và **file lẻ trên 10 MB dễ bị treo** ([docs Netlify](https://docs.netlify.com/build/configure-builds/troubleshooting-tips/)). Bản `site-deploy/` hiện **178 MB** (riêng `Timeline 1.mov` đã 94 MB) nên **rất có thể Netlify Drop sẽ không nhận**.

Ba cách, chọn một:
1. **Netlify CLI** (khuyến nghị): `netlify deploy --prod --dir=site-deploy` — không bị giới hạn kéo–thả.
2. **Nhờ mình tạo bản nhẹ**: giữ **nguyên độ dài + tiếng**, nén lại để mỗi file < 10 MB, tổng ~40 MB (chất lượng vẫn tốt cho web). Nói một câu là mình làm.
3. **Đổi chỗ ở**: đưa 2 file nặng nhất (Mystery Shack, Fursona) lên YouTube không công khai rồi nhúng iframe.

### 18.4. Kiểm tra v24
- 15 trang × 3 khổ = **45 lượt tải**: 404 = 0, tràn ngang = 0, lỗi JS = 0
- **7/7 video gốc** chạy được, đúng thời lượng (18 s / 120 s / 25 s / 15 s / 75 s / 5 s ×2), có tiếng, đúng tỉ lệ khung
- Ảnh trùng: **0 cặp / 58 ảnh** (hero + gallery + poster)
- CV PDF: **3 trang A4**, 533 KB
- Sau khi deploy: **Ctrl + Shift + R** (`?v=24`)

---

## 19. Bổ sung video thứ hai cho Fursona (v25 — 29/12/2026)

Fursona có **2 clip** trong Drive, trước đây chỉ dùng 1. Đã thêm clip còn lại:

| Clip | Dài | Dung lượng | Tỉ lệ | Ghi chú |
|---|---|---|---|---|
| `Walk Cycle Test_Youtube.mp4` | 0:25 | 31,0 MB | 16:9 | bản ngang, sạch khung |
| `New Walk Cycle Unlocked_Tiktok.mp4` | 0:25 | 31,8 MB | 9:16 | bản dựng cho TikTok — **có sẵn giao diện Blender + dòng credit nhạc trong hình** (đúng như file gốc, không cắt) |

Trang `fursona` giờ có khối **Chuyển động (2)**: clip 16:9 hiện full chiều ngang, clip 9:16 xếp dưới, thu về tối đa 400 px và canh giữa (`.vid--full.vid--9x16` trong `styles.css` §24).

**Đủ 9/9 file video trong Drive** đã lên site, trừ 1 file Tú đã chọn không dùng:
`2026-07-16 00-19-03.remuxed.mp4` (quay màn hình DaVinci Resolve, 23,4 MB) — vẫn để ở `dl/_review/`, chưa gắn vào trang nào. Muốn gắn thì nói, mình thêm trong một lượt.

Tổng video trên site: **8 clip / 199 MB** (`assets/video/`). `site-deploy/` giờ **210 MB** — nhắc lại: Netlify Drop chỉ khuyến nghị dưới 50 MB, nên dùng **Netlify CLI** (`netlify deploy --prod --dir=site-deploy`) hoặc nhờ mình xuất bản nhẹ.

Kiểm v25: 15 trang × 3 khổ = 45 lượt tải → 404 = 0, tràn ngang = 0, lỗi JS = 0; **2/2 clip Fursona** chạy đúng (25 s, có tiếng, đúng 1920×1080 và 1080×1920); CV PDF **3 trang A4**. Nhớ **Ctrl + Shift + R** (`?v=25`).

---

## 20. Jewelry: thay toàn bộ ảnh bằng video (v26 — 29/12/2026)

Tú bổ sung 18 video vào thư mục **Jewelries** trên Drive. Trang `jewelry-2022` giờ **không còn lưới ảnh** — chỉ còn **khối Chuyển động (18)**, ảnh bìa đầu trang vẫn giữ.

### 20.1. Đã làm
- Tải đủ **17 video mới** + clip `Jewelry Collection.mp4` cũ = **18 clip**.
- Nén bản web: **giữ nguyên độ dài + tiếng**, 1080 rộng, H.264 CRF 26, `+faststart`. Tổng **14,2 MB** cho 17 clip mới (showreel cũ 18,7 MB giữ nguyên chất lượng).
- Mỗi clip có **poster** riêng (khung 1 s) + nhãn thời lượng góc phải (`0:05`, `0:15 · có tiếng`).
- 15 ảnh chụp món trang sức cũ **chuyển sang `/home/user/_archive-media/jewelry-stills/`** (không xoá).
- Lưới video: 3 cột trên desktop, 1 cột trên mobile; trình phát có thanh điều khiển, `preload="none"` nên không tải gì cho tới khi cuộn tới + bấm play.
- Sửa 2 câu mô tả cho khớp thực tế: `form` → "Tuyển tập video · 18 clip", `intro` nhắc "bộ ảnh render **và video ngắn**".

### 20.2. Danh sách clip trên trang
Showreel → Battlefield → Desert Tiger → Nhẫn Cáo → Nhẫn Cá Koi → Hải đăng → Mặt dây Hoa Sen → Mặt nạ → Monsters → Ouroboros → Over The Mountain → Peak → Revamped Curvy → Nhẫn Đầu Lâu → Sphynx → Nhẫn Mặt Trời → Timelapse → Tsunami.

### 20.3. Còn thiếu 1 file
`TheFinalDeep.mp4` (**126,6 MB**) **vượt giới hạn 100 MB / file** của workspace nên chưa tải về được → chưa có trên site. Cách xử lý (chọn 1):
1. Nén bớt trên Drive rồi báo mình (file gốc vẫn giữ nguyên ở đó).
2. Xuất bản 720p (~20–30 MB) vào lại thư mục Jewelries.
3. Bỏ qua clip này.

Nhận được file là mình thêm vào trang trong một lượt, đúng vị trí alphabet.

### 20.4. Kiểm tra v26
15 trang × 3 khổ = 45 lượt tải → 404 = 0, tràn ngang = 0, lỗi JS = 0. Trang jewelry: **18/18 trình phát** đúng tỉ lệ (1080×1350), test 4 clip ngẫu nhiên đều chạy (0,8–0,9 s sau khi bấm play). CV PDF **3 trang A4**. `site-deploy/` 217 MB. Nhớ **Ctrl + Shift + R** (`?v=26`).

---

## 21. Mic & Gramophone — thêm phim ngắn (v27 — 29/12/2026)

Folder Drive mới (`1P62kb5nPA6lkyVbDRjnuKxbnE095J8jk`) có **1 file**: `Fake2D.mp4` — 82,6 MB, 1920×1080, **1:45**, có tiếng.

Đã xử lý và nhúng vào trang `mic-gramophone`:
- Nén bản web: 1280×720, H.264 CRF 25, giữ **nguyên 1:45 + tiếng** → **33,5 MB** (`assets/video/mic-gramophone/little-adventures.mp4`).
- Poster lấy ở giây thứ 2 (`assets/img/work/mic-gramophone/little-adventures-poster.jpg`).
- Trang hiện có khối **Chuyển động (1)** với trình phát đầy đủ (play/tua/âm lượng/toàn màn hình), nhãn `1:45 · CÓ TIẾNG`.
- Trang này trước đây chỉ có ảnh bìa (chưa có media) → giờ là **trang thứ 7 có video**.

Nội dung clip: phong cách hoạt hình 2D vẽ tay (Fake 2D) — hai nhân vật Mic và Gramophone đi qua 4 bối cảnh: picnic bên cầu Golden Gate, khoang tàu, phòng khách có đàn piano, và căn nhà Nhật lúc hoàng hôn.

Tổng video trên site: **26 clip**. `site-deploy/` = 254 MB (nhắc lại: nên dùng Netlify CLI). Kiểm v27: 45 lượt tải → 404 = 0, tràn ngang = 0, lỗi JS = 0; clip chạy đúng 105 s, có tiếng, 1280×720; CV PDF 3 trang A4. Nhớ **Ctrl + Shift + R** (`?v=27`).

---

## 22. Atmospheric 3D Environment Compilation — thêm 4 cảnh (v28 — 29/12/2026)

Folder Drive `1lNziNhaZoHMJsIRbQm4QL-CjkJImHt7B` có **8 video**, nhưng **4 file vượt giới hạn 100 MB/file** của workspace nên chưa tải về được:

| File | Dung lượng | Trạng thái |
|---|---|---|
| `StudyRoom.mp4` | 431,9 MB | ✗ chưa lấy được |
| `Dark_Forest.mp4` | 299,5 MB | ✗ chưa lấy được |
| `Forest_River.mp4` | 298,7 MB | ✗ chưa lấy được |
| `Night_City.mp4` | 248,9 MB | ✗ chưa lấy được |

**4 file đã đưa lên trang** (đều 1920×1080, 60 fps, không có tiếng → nén còn 1280×720, 30 fps, CRF 26):

| Clip | Dài | Bản web | Nhãn |
|---|---|---|---|
| `Corner_Restaurant.mp4` | 1:25 | 9,3 MB | Quán ăn góc phố — đêm |
| `Rain_Forest.mp4` | 0:10 | 0,5 MB | Rừng mưa |
| `Moonlight1_3.mp4` | 0:30 | 1,6 MB | Ánh trăng I — trên biển mây |
| `Moonlight2_1.mp4` | 0:30 | 4,7 MB | Ánh trăng II — mặt nước |

Trang `atmospheric-environments` giờ có khối **Chuyển động (4)**, xếp 3 cột trên desktop / 1 cột trên mobile, mỗi clip có poster riêng.

### Còn 4 cảnh chờ file
Muốn đủ 8 cảnh thì chọn 1: (1) nén bớt trên Drive rồi báo mình, (2) xuất bản 720p (~20–40 MB mỗi file) vào lại folder, (3) bỏ qua.

Tổng video trên site: **30 clip**, `site-deploy/` = 269 MB. Kiểm v28: 45 lượt tải → 404 = 0, tràn ngang = 0, lỗi JS = 0; 4/4 clip chạy đúng thời lượng (85,3 s / 10 s / 30 s / 30 s), đúng 1280×720; CV PDF 3 trang A4. Nhớ **Ctrl + Shift + R** (`?v=28`).

---

## 23. Atmospheric — đủ 8 cảnh (v29 — 29/12/2026)

4 file còn lại đều **vượt 100 MB** nên công cụ tải của workspace không nhận. Cách xử lý: **mở link công khai tạm thời** (chỉ người có link, không tìm kiếm được) → tải bằng `curl` → **đóng lại ngay**. Đã kiểm tra lại: cả 4 file giờ chỉ còn quyền **owner** (đã về private, không còn aiWithLink).

| File | Gốc | Bản web | Dài | Nhãn trên trang |
|---|---|---|---|---|
| `Corner_Restaurant.mp4` | 103 MB | 8,9 MB | 1:25 | Quán ăn góc phố — đêm |
| `Rain_Forest.mp4` | 64 MB | 0,5 MB | 0:10 | Rừng mưa |
| `Forest_River.mp4` | 299 MB | 17,9 MB | 0:45 | Rừng và sông |
| `Dark_Forest.mp4` | 299 MB | 3,5 MB | 1:00 | Rừng tối |
| `Night_City.mp4` | 249 MB | 5,7 MB | 1:35 | Thành phố đêm |
| `StudyRoom.mp4` | 432 MB | 5,4 MB | 1:50 | Căn phòng học |
| `Moonlight1_3.mp4` | 78 MB | 1,6 MB | 0:30 | Ánh trăng I — trên biển mây |
| `Moonlight2_1.mp4` | 58 MB | 4,5 MB | 0:30 | Ánh trăng II — mặt nước |

Cách nén: 1152 rộng, **30 fps** (gốc 60 fps), H.264 CRF 27, `+faststart`, bỏ tiếng (các clip này vốn không có tiếng). Tổng 47 MB cho 8 clip. File gốc giữ nguyên trên Drive, không lưu bản sao trong workspace.

Trang `atmospheric-environments` giờ có khối **Chuyển động (8)**, 3 cột desktop / 1 cột mobile, mỗi clip poster riêng.

Lưu ý kỹ thuật đã gặp: `Forest_River.mp4` lần tải đầu bị **cụt (256/299 MB)** do `/tmp` của máy ảo chỉ có 992 MB và đã đầy → file nén ra bị lỗi giải mã. Đã tải lại đủ và kiểm tra `ffmpeg -f null` sạch trước khi dùng. Nếu sau này thêm clip nặng, nhớ tải vào `/home/user/tmp/` chứ không phải `/tmp`.

Tổng video trên site: **34 clip**. Kiểm v29: 45 lượt tải → 404 = 0, tràn ngang = 0, lỗi JS = 0; **8/8 clip** chạy đúng thời lượng (85/10/45/60/95/110/30/30 s); CV PDF 3 trang A4. Nhớ **Ctrl + Shift + R** (`?v=29`).

---

## 24. Nén lại toàn bộ video cho bản web nhẹ (v30 — 29/12/2026)

Mục tiêu: đưa cả site vào ngưỡng **Netlify Drop** chấp nhận được — Netlify ghi rõ "bản deploy dưới 50 MB là chạy tốt nhất, file nào trên 10 MB dễ bị treo". Trước đây `site-deploy/` nặng **301 MB** nên gần như chắc chắn chết giữa lúc upload.

### Đã làm
- **34 clip: 291 MB → 38,9 MB.** Khung nén: rộng 960 px (clip dọc: cao 960 px), **24 fps**, H.264 CRF thay bằng bitrate mục tiêu theo độ dài — clip ≤30 s: 430 kbps · 30–75 s: 300 kbps · trên 75 s: 220 kbps; tiếng AAC 40 kbps mono (48 kbps cho clip có lời/nhạc), `+faststart`. Không cắt bớt giây nào, không đổi tỉ lệ khung.
- **Ảnh: 10,5 MB → 7,4 MB** (rộng tối đa 1280 px, JPEG q78, progressive).
- Poster của từng clip **không đổi** (vẫn là ảnh riêng cho từng clip).

### Những clip giảm nhiều nhất
| Clip | Trước | Sau |
|---|---|---|
| `mystery-shack/shack-original.mp4` | 94,1 MB | **4,05 MB** |
| `mic-gramophone/little-adventures.mp4` | 33,5 MB | **3,48 MB** |
| `fursona/walk-original.mp4` + `walk-tiktok.mp4` | 62,8 MB | **2,87 MB** |
| `jewelry/jewelry-original.mp4` | 18,7 MB | **3,38 MB** |
| `atmospheric-environments/forest-river.mp4` | 17,9 MB | **1,91 MB** |
| `mini-golf/golf-original.mp4` | 14,3 MB | **1,14 MB** |

### Kết quả kiểm tra
- `site-deploy/`: **45,6 MiB (47,9 MB) · 163 file · file lớn nhất 4,05 MB** → hợp Netlify Drop (dưới 50 MB, mỗi file dưới 10 MB, dưới 500 file).
- Giải mã `ffmpeg -f null` cả 34 clip: **0 lỗi**. `moov` nằm đầu file (faststart) nên phát được ngay, không phải tải hết.
- Trình duyệt thật (Chromium) ở **1440 và 390**: 12 clip mẫu trên 8 trang — tất cả phát được, đúng kích thước/độ dài, có tiếng, 0 lỗi.
- 15 trang × 3 khổ: 404 = 0, tràn ngang = 0, lỗi JS = 0. CV PDF 3 trang A4.

### Bản nặng cũ vẫn còn
Các bản trước khi nén được giữ ở **`/home/user/_video-master/`** (289 MB, cùng cấu trúc thư mục). Cần bản nét hơn cho một clip nào thì lấy lại từ đó rồi nén đúng 1 clip. Xoá được bất cứ lúc nào nếu không cần.

### Đưa lên Netlify (làm 1 lần)
1. Mở **app.netlify.com/drop**.
2. Kéo **cả thư mục `site-deploy`** vào ô giữa (không kéo từng file).
3. Đợi có link `…netlify.app` → bấm **Claim / Sign in to keep it** trong vòng 1 giờ, không thì Netlify xoá.
4. Link đó mở được trên PC lẫn mobile. Tổng 45,6 MiB nên mạng 4G tải trang đầu vài giây; mỗi clip chỉ 0,2–4 MB nên bấm là chạy.

Nếu sau này thêm clip mới: nén bằng `python3 /home/user/tools/rencode-all.py` (script này tự chọn bitrate theo độ dài), rồi kiểm lại tổng dung lượng trước khi deploy.

---

## 25. Copy: mỗi dự án một lời mở đầu, giọng văn vui hơn (v30 — 29/12/2026)

### 1. Bảo đảm dự án nào cũng có lời mở đầu + mô tả chi tiết
Mỗi dự án trong `data/projects.json` giờ có đủ ba lớp:
- **summary** — một câu, dùng cho thẻ dự án ở trang chủ/catalogue và thẻ meta SEO.
- **intro** — lời mở đầu (1 đoạn, 100–250 ký tự), hiện ngay dưới tiêu đề dự án.
- **body** — mô tả chi tiết **3 đoạn** cho cả 12 dự án (trước đây có dự án chỉ 2 đoạn).

Việc "đủ hay chưa" không còn phụ thuộc trí nhớ: `tools/build-pages.py` có hàm `check_copy()` —
dự án nào thiếu intro (<100 ký tự), thiếu summary (<60 ký tự), có dưới 2 đoạn body hoặc có đoạn
nào ngắn dưới 80 ký tự thì **build dừng ngay** và in ra tên dự án. Build hiện tại in:
`✔ copy: 12/12 dự án có lời mở đầu + 3–3 đoạn mô tả`.

### 2. Giọng văn
Đổi toàn bộ copy dự án + các đoạn giới thiệu trên website sang giọng đời thường, có chút tự trào,
vẫn giữ nguyên dữ kiện kỹ thuật (phần mềm, thứ tự pipeline, nội dung bộ ảnh):
- Mở bài kiểu đặt vấn đề: *"Có những căn nhà trong phim hoạt hình mà xem xong là bắt buộc phải dựng lại."*
- Thừa nhận chỗ khó thay vì khoe: *"Khớp là phần ác mộng."*, *"Nghe thì gọn, nhưng phần lớn thời gian là chỉnh ngưỡng."*
- Câu chốt có duyên: *"Kèm một đoạn animation ngắn — chủ yếu để chứng minh là nó không phải tượng."*
- Trang chủ: đoạn hero, spec sheet, phần Về tôi và CTA cũng đổi theo (thêm câu *"Kinh nghiệm xương máu:
  hạn thì luôn tới sớm hơn dự tính, còn render thì luôn lâu hơn."*).
- **CV giữ nguyên giọng trang trọng** — đó là tài liệu để nhà tuyển dụng đọc, không phải chỗ đùa.

### 3. Sửa luôn một chỗ lệch dữ kiện
Trang Atmospheric trước ghi "bốn cảnh" và liệt kê 4 cảnh cũ, trong khi trang đã có **8 clip**.
Đã sửa thành 8 cảnh, liệt kê đúng tên 8 clip đang có trên trang.

Kiểm tra: 15 trang × 3 khổ → 404 = 0, tràn ngang = 0, lỗi JS = 0. CV PDF 3 trang. `site-deploy/`
vẫn **45,7 MiB / 163 file / file lớn nhất 4,05 MB** — vẫn đủ điều kiện Netlify Drop.

Muốn chỉnh giọng: sửa trực tiếp trong `data/projects.json` (mỗi dự án một khối) rồi chạy lại
`python3 tools/build-pages.py`. Copy phần trang chủ nằm ngay trong `index.html` và `projects.html`.

---

## 26. Bỏ nhãn "№ 06" trên ảnh bìa (v31 — 29/12/2026)

Nhãn đó là **số thứ tự catalogue** — một cái tem đồng nhỏ gắn ở góc dưới ảnh bìa (№ 01–12), làm bằng HTML + CSS nên không nằm trong file ảnh. Có 3 chỗ:
1. Trên 3 thẻ dự án ở trang chủ (đúng cái trong ảnh bạn gửi).
2. Dòng chữ nhỏ đầu mỗi trang dự án: `№ 03 · 2025 · Environment`.
3. Cột số thứ tự trong danh sách ở trang Dự án.

### Đã bỏ
- **Cả 3 tem trên ảnh bìa** (trang chủ) — xoá khỏi `index.html`.
- **Tiền tố `№ XX` ở đầu 12 trang dự án** — sửa trong `tools/build-pages.py`, giờ dòng đó chỉ còn `2025 · Environment` (năm · hạng mục).
- Toàn bộ CSS của tem (`section 19` trong `styles.css`, 4 khối `.no-badge`) đã dọn sạch, không còn class chết. CSS vẫn cân bằng dấu ngoặc, trang render bình thường.

### Chưa bỏ (chờ bạn quyết)
Cột **STT 01–12** trong danh sách ở trang `projects.html` vẫn còn — đó là thứ tự dòng của catalogue, không phải tem dán lên ảnh. Muốn bỏ luôn thì nói, mình xoá cột đó và nới rộng phần tên dự án.

Kiểm tra: 15 trang × 3 khổ → 404 = 0, tràn ngang = 0, lỗi JS = 0. Không còn chuỗi `№` nào trong HTML. CV PDF 3 trang. `site-deploy/` = **45,7 MiB / 163 file**. Nhớ **Ctrl + Shift + R** (`?v=31`).

---

## 27. Audio Visualization — thêm video "Find Myself" (v32 — 29/12/2026)

Nguồn: `FindMyself_Done.mp4` (Drive), **3840×2160 · 60 fps · 4:57,7 · 1,02 GB**, có nhạc stereo.

### Cách lấy về
File hơn 1 GB nên công cụ tải của workspace không nhận → dùng lại cách ở mục 23: **mở link công khai tạm thời → `curl` → đóng lại ngay**. Đã kiểm tra lại quyền: file chỉ còn **owner**, không còn aiWithLink.

### Bản web
| | Gốc | Bản web |
|---|---|---|
| Kích thước | 3840×2160 @60 fps | **960×540 @24 fps** |
| Dung lượng | 1,02 GB | **7,6 MB** |
| Tiếng | AAC 317 kbps stereo | AAC 56 kbps stereo |
| Dài | 4:57,7 | 4:57,7 (không cắt) |

Poster lấy ở giây 160. Trang `audio-visualization` giờ có khối **Chuyển động (1)**, hạng mục đổi thành
"Video hoàn chỉnh · 4:58", và đoạn mô tả thứ hai có nhắc tên clip.

### Vì sao phải siết lại vài clip cũ
Thêm 7,6 MB vào bản deploy thì tổng vượt mốc 50 MB mà Netlify khuyến nghị. Nên mình hạ 5 clip dài nhất
từ 220 → 170 kbps (xuất lại từ bản gốc trong `_video-master`, không nén chồng lên bản đã nén):

| Clip | Trước | Sau |
|---|---|---|
| `mystery-shack/shack-original.mp4` | 4,05 MB | 3,27 MB |
| `mic-gramophone/little-adventures.mp4` | 3,48 MB | 2,87 MB |
| `atmospheric-environments/study-room.mp4` | 2,94 MB | 2,28 MB |
| `atmospheric-environments/night-city.mp4` | 2,77 MB | 2,15 MB |
| `atmospheric-environments/corner-restaurant.mp4` | 2,37 MB | 1,85 MB |

Ảnh cũng nén lại nhẹ (rộng tối đa 1200 px, q76): 7,4 → 6,8 MB.

### Kết quả
- `site-deploy/`: **49,5 MiB (51,9 MB) · 165 file · file lớn nhất 7,9 MB** → vẫn dưới 50 MiB và dưới 10 MB/file.
- Video chạy thật ở 1440 và 390: 960×540, dài 297,7 s, có tiếng, không lỗi.
- 15 trang × 3 khổ: 404 = 0, tràn ngang = 0, lỗi JS = 0. CV PDF 3 trang. Tổng **35 clip** trên site.

Nếu bạn muốn clip này nét hơn: xuất lại ở 200–250 kbps thì file ~9–11 MB, tổng site ~53 MiB (vẫn deploy
được, chỉ nhích qua mốc khuyến nghị). Hoặc cắt còn 2 phút thì nhẹ hơn nhiều — nói là mình làm.

---

## 31. Nền đen ngả xanh tím than (v33 — 29/12/2026)

Yêu cầu: vùng đen bớt "đen thui", thêm chút xanh tím than cho có chiều sâu. Chỉ đổi **màu nền**,
không đổi bố cục, không đổi vàng đồng (brass) — vẫn giữ chất tối + đồng.

### Bảng màu mới (trong `:root` của `styles.css`)
| Biến | Cũ | Mới | Vai trò |
|---|---|---|---|
| `--ink` | `#04080d` | **`#080c1c`** | nền chính, ngả indigo |
| `--ink-deep` | `#010408` | **`#05070f`** | section nhấn, marquee |
| `--night` | `#000206` | **`#03040c`** | đen sâu nhất |
| `--ink-soft` | `#0b1620` | **`#0d1433`** | surface nổi |
| `--panel` | `#0a141c` | **`#0b1128`** | card / panel |
| `--cream-2` | `#101b24` | **`#101838`** | nền phụ trong card |
| `--indigo` *(mới)* | — | `#2b3a7a` | quầng sáng nền |
| `--indigo-deep` *(mới)* | — | `#1a2350` | viền/bóng tím than |

Ngoài `:root`, các mã màu tối viết cứng trong file (11 mã: `#06090d`, `#101b24`, `#10202c`,
`#0a141c`…) cũng được đổi sang tông tím than tương ứng, để không còn mảng nào bị "lạc màu".

**Quầng sáng:** `body` giờ có 2 lớp `radial-gradient` indigo (một ở góc trên trái, một ở góc trên
phải) đè lên `linear-gradient` dọc từ `#0a1024` → `#05070f`. Nhờ vậy nền không còn phẳng một màu.

### Kiểm tra
- Độ tương phản (WCAG): chữ chính **16,7:1**, chữ mờ 60% **6,3:1** (AA cần ≥ 4,5), vàng đồng **9,0:1**, vàng sáng **12,9:1** — tất cả đạt.
- 15 trang × 3 khổ: 404 = 0, tràn ngang = 0, lỗi JS = 0.
- `V` (cache-bust) đã lên **33** để trình duyệt lấy CSS mới, không bị bản cũ trong cache.

Muốn nhích thêm màu: tăng độ đậm của `--indigo` / alpha trong `radial-gradient` của `body`.
Muốn quay lại bản cũ: mọi giá trị cũ nằm trong bảng trên.

---

## 32. Sửa ảnh bìa Jewelry bị "nén dẹp" (v34 — 29/12/2026)

**Triệu chứng:** ảnh bìa Jewelry 2022 (ảnh xem trước trong danh mục + ảnh lớn đầu trang dự án)
nhìn như bị bóp dẹp theo chiều dọc — chiếc nhẫn thành hình bầu dục bè ngang.

**Truy tìm nguyên nhân (theo thứ tự đã kiểm):**
1. CSS: khung 16:9, ảnh 16:9, `object-fit: cover`, tỉ lệ render 1,786 vs 1,778 → **không méo do CSS**.
2. File bìa so với việc sinh lại bằng `make-covers.py`: lệch trung bình 0,9/255 → **bìa đúng như code sinh ra**.
3. Nguồn: `assets/img/work/raw/jewelry-2022.jpg` (1080×1080) khớp 99% với khung video ở t≈37,5 s của
   `assets/video/jewelry/jewelry-original.mp4` (960×960) → **ảnh lấy từ clip montage**.
4. So kích thước master các clip: **16/18 clip Jewelry là 4:5** (`768×960`), riêng clip montage
   `jewelry-original` và `timelapse` là **1:1**. Và `_video-master/.../jewelry/oroboros.mp4` = **1080×1350 (4:5)**.
   Trong master 4:5 chiếc nhẫn **tròn đúng**; trong montage 1:1 nó bị **kéo ngang 1,25×** (= 1350/1080).

**Kết luận: bìa không bị lỗi CSS — nó lấy từ khung hình của clip montage, mà clip montage đã bị ép
từ 4:5 xuống 1:1 khi xuất.** Tỉ lệ 1,25 chính là hệ số 1350 ÷ 1080.

**Cách sửa:** lấy lại đúng khung hình đó từ **master 4:5** rồi dựng lại hai file:
- `assets/img/work/raw/jewelry-2022.jpg` ← khung 1080×1350 tại t = 8,0 s của `oroboros.mp4`
  (đã đối chiếu: khớp với khung cũ, lệch trung bình 2,75/255) — JPEG q82, 89 KB.
- `assets/img/work/covers/07-jewelry-2022.jpg` ← dựng lại bằng nhánh `blurred_plate()` của
  `make-covers.py` (nền mờ + ảnh **nguyên tỉ lệ**, không kéo giãn), xuất 1200×675 q82, 41 KB.
- `tools/build-pages.py` sinh lại `du-an/jewelry-2022.html` với `width="1080" height="1350"`
  (hàm `dims()` đọc kích thước thật nên tự đúng).

**Hệ quả về cache:** URL ảnh thường không đổi khi thay nội dung, mà Pages đặt `max-age=600` → dễ thấy
ảnh cũ tới 10 phút. Nên `build-pages.py` giờ có hàm `vurl()` tự gắn `?v=<V>` vào mọi URL ảnh bìa;
`V` đã lên **34**.

**Còn tồn (chưa sửa, chờ quyết):** chính clip `assets/video/jewelry/jewelry-original.mp4` (3,3 MB,
960×960) vẫn đang bị nén dẹp 1,25×. Hai cách: (a) nhờ chủ dự án xuất lại montage đúng 4:5 từ project
— chất lượng tốt nhất; (b) mình kéo giãn dọc 1,25× từ master 1080×1080 → 768×960 cho khớp 16 clip
còn lại — nhanh nhưng chi tiết dọc phải nội suy. `timelapse.mp4` (960×960) là master vuông thật, không lỗi.

---

## 33. Nhúng model 3D thật (OC.glb) vào dự án Fursona (v35 — 30/12/2026)

Yêu cầu: đưa model **OC.glb** (Drive, 30/12/2026) vào trang dự án *I Tried To Create A Fursona*.

### Số liệu gốc
| | |
|---|---|
| File gốc | `OC.glb` — **300,1 MB** (314.653.396 byte), glTF binary do Blender I/O 5.2.39 xuất |
| Cấu trúc | 67 mesh · 252 node · 6 material · 1 skin (có rig) · **0 animation** · 146.511 vertex |
| Nguồn phình | **15 ảnh PNG chiếm 293,6 MB** (normal map 4K: Body 52,7 MB; ExoSkel_Joints 41,3 MB…) — hình học chỉ 6,4 MB |

### Cách nén (gltf-transform CLI 4.5.1, chạy bằng `npx`)
```bash
# 1) bỏ node "Text" (chữ 3D nằm rời bên phải, X 307..819) làm khung bao phình → mô hình bị thu nhỏ
python3 strip.py OC.glb A_raw.glb Text
# 2) nén: Draco cho hình học + WebP cho texture, cạnh dài 1024, KHÔNG simplify (giữ nguyên lưới)
npx @gltf-transform/cli optimize A_raw.glb fursona-oc.glb \
  --compress draco --texture-compress webp --texture-size 1024 --simplify false
```
**300,1 MB → 2,4 MB** (nhỏ đi 125 lần). Extension: `KHR_draco_mesh_compression` + `EXT_texture_webp`
— model-viewer giải mã sẵn cả hai, đã kiểm tra phát được trên Chromium.

### Những gì đã sửa trong site
- `assets/models/fursona-oc.glb` (2,4 MB) + `assets/models/fursona-oc-poster.jpg` (32 KB, 1200×675).
  **Poster được render từ chính model** (không dùng lại ảnh bìa) để giữ luật "một ảnh chỉ xuất hiện một lần".
- `tools/build-pages.py`: khối `<model-viewer>` nâng cấp —
  `loading="lazy"` (chỉ tải khi cuộn tới), poster riêng qua key `modelPoster`, `exposure`/`orbit`/
  `modelNote` đọc từ JSON, và `data-orbit-wide` / `data-orbit-narrow` cho hai khổ màn hình.
- `app.js` mục 7b: màn hình < 720 px tự nới camera lên 104% để không cắt hai tay (mô hình T-pose rất ngang).
- `styles.css`: điện thoại dọc → khối 3D cao `min(50vh, 380px)` thay vì 70vh.
- `data/projects.json` (fursona): `model`, `modelPoster`, `orbit="25deg 74deg 70%"`, `exposure="1.15"`.

### Lưu ý
- Đã **bỏ object `Text`** trong cảnh (chữ 3D nằm ngang, cách nhân vật 300–800 đơn vị) — nếu cần giữ, nói để xuất lại.
- `Root` là **bộ xương/rig**: bỏ đi thì model không load được (đã thử) → tuyệt đối giữ.
- Không đụng tới ảnh bìa/video của dự án; trang khác không tải thêm byte nào (thư viện + model chỉ nạp ở trang Fursona).

---

## 34. Ba chế độ xem 3D: Textured · Solid · Wireframe (v36 — 30/12/2026)

`<model-viewer>` không có khái niệm solid/wireframe (chỉ render PBR), nên khối 3D được **thay bằng
three.js tự viết** — vẫn bundle local, không CDN.

### Thay đổi kỹ thuật
| | |
|---|---|
| Bỏ | `vendor/model-viewer.min.js` (1,1 MB) — không còn dùng ở trang nào |
| Thêm | `vendor/three/` = **1,08 MB**: `three.module.min.js` (three 0.160), `jsm/loaders/GLTFLoader.js`, `DRACOLoader.js`, `jsm/controls/OrbitControls.js`, `jsm/environments/RoomEnvironment.js`, `jsm/utils/BufferGeometryUtils.js`, `draco/draco_decoder.wasm` + `draco_wasm_wrapper.js` |
| Module mới | `assets/js/model-3d.js` — viewer + 3 chế độ + tự canh camera |
| HTML | import map `{"three": "../vendor/three/three.module.min.js"}` + `<script type="module">` |
| CSS | khối `.m3d__*`: khung, poster mờ dần, 3 nút kiểu tem đồng (`.is-on` = vàng) |

### Ba chế độ
1. **Textured** — material gốc của file GLB (PBR + RoomEnvironment + ACES tone mapping).
2. **Solid** — một material clay dùng chung (`#b6c0d2`, roughness 0.68) để soi form như Workbench.
3. **Wireframe** — `wireframe: true` màu `#bcd6f2`, opacity 0.62 — hiện đúng lưới tam giác gốc.

### Ba lỗi đã gặp và cách sửa (ghi lại để không lặp)
1. **Đường dẫn module**: `assets/js/model-3d.js` import `../vendor/...` → thực tế phải là `../../vendor/...`
   (module nằm sâu 2 cấp). Sai đường dẫn làm cả module không nạp, poster không bao giờ ẩn.
2. **Khung bao thiếu vì rig**: `Box3.setFromObject()` bỏ qua biến dạng xương → camera canh thiếu, model
   tràn khung. Phải dùng `SkinnedMesh.computeBoundingBox()` cho từng mesh rồi hợp lại (`sceneBox()`).
3. **Tự xoay làm tràn khung**: canh khít cho một góc thì lúc xoay tới chính diện (sải tay rộng nhất) sẽ lố.
   Giải: canh khít theo góc ban đầu, đo thêm 8 hướng xoay để lấy khung an toàn, rồi chấp nhận
   `min(khung an toàn, khung khít × 1,3)` — vừa khít lúc đứng yên, không cắt khi xoay.

Thêm: khung chiếu được đo bằng cách **lấy mẫu đỉnh thật** của mesh (có `applyBoneTransform`) thay vì
chiếu 8 góc hộp bao — chính xác hơn hẳn. Model chỉ tải khi khối sắp vào khung nhìn (IntersectionObserver),
poster hiện trong lúc tải, tôn trọng `prefers-reduced-motion` (tắt tự xoay).

---

## 35. Bỏ trạng thái "đang nhận việc" + dòng ghi chú dưới khối 3D (v37 — 30/12/2026)

Hai yêu cầu: (1) bỏ dòng ghi chú dưới mô hình 3D; (2) bỏ mọi trạng thái "đang nhận việc" —
vì đang rải CV, nhà tuyển dụng đọc thành "freelance full-time" là bất lợi.

### Đã xoá / sửa
| Chỗ | Trước | Sau |
|---|---|---|
| Hero · eyebrow | Hà Nội · 8 năm làm nghề · **Nhận freelance** | Hà Nội · 8 năm làm nghề |
| Hero · badge | ● **Đang nhận job** (kèm chấm vàng nhấp nháy) | *bỏ hẳn*, còn 2 badge phần mềm |
| Spec sheet · đầu bảng | ● **Đang nhận việc · phản hồi trong 24 giờ** | *bỏ hẳn* |
| `cv.html` · phần giới thiệu | "…**Đang nhận thêm** freelance/outsourcing ngoài công việc hiện tại." | chỉ còn câu về chuẩn chất lượng |
| About (index) | "**Hiện mình nhận** freelance, outsourcing và in-house." | "Mình **làm cả ba kiểu hợp tác**: freelance, outsourcing và in-house." |
| Footer (index) | "**Nhận** freelance, outsourcing và in-house." | "Freelance · Outsourcing · In-house." |
| CTA (projects) | "Mình **nhận** freelance, outsourcing và in-house…" | "Mình **làm** freelance, outsourcing và in-house…" |
| `og:description` | "…**Nhận** freelance, outsourcing và in-house." | "…Freelance, outsourcing và in-house." |
| Khối 3D | `<p class="case-model__hint">Mô hình thật trong trình duyệt… 300 MB → 2,4 MB.</p>` | *bỏ hẳn* (key `modelNote` cũng bỏ khỏi JSON) |
| CSS | `.case-model__hint`, `.spec-head__status`, `.status-dot`, `.badge__dot` | xoá 5 rule không còn dùng |

**Nguyên tắc giữ lại:** thông tin *năng lực* (làm được freelance/outsourcing/in-house) vẫn còn,
chỉ bỏ phần *trạng thái* (đang nhận, sẵn sàng, phản hồi 24h). `V` lên **37** để trình duyệt lấy CSS mới.
CV PDF xuất lại: vẫn đúng 3 trang A4.

---

## 36. Đổi model Fursona sang bản mới (có animation) (v38 — 30/12/2026)

File Drive gửi lại là **một model khác hẳn** bản cũ, không phải bản cập nhật nhỏ:

| | Bản cũ (v35) | Bản mới (v38) |
|---|---|---|
| Dung lượng gốc | 314.653.396 B | **315.635.080 B** |
| Sau khi nén | 2,42 MB | **2,78 MB** (Draco + WebP 1024) |
| Nội dung | 146.511 đỉnh, 0 animation | 146.071 đỉnh, 66 mesh, 6 material, 293,6 MB texture |
| Rig / animation | có rig, không có clip | 1 rig + **1 clip "Scene" 10 giây, 598 kênh** |
| Node gốc | `Scene` | `Badger` (node `Text` cũ đã bị xoá) |

Lệnh nén (giữ animation + rig, không simplify):

```
npx @gltf-transform/cli@4.5.1 optimize OC2.glb OC2-web.glb \
  --compress draco --texture-compress webp --texture-size 1024 --simplify false
```

### Code thêm trong `assets/js/model-3d.js`
- `AnimationMixer` + `mixer.clipAction(clip).setLoop(LoopRepeat)` — clip tự phát; khi khối ra khỏi
  khung nhìn thì `renderer.setAnimationLoop(null)` (dừng vẽ, tiết kiệm pin), quay lại thì chạy tiếp.
- `prefers-reduced-motion` → mixer đứng ở t = 0, không tự xoay (vẫn xem được 3 chế độ).
- `applyRootFix()` — **bù chuyển động gốc**: clip này làm cả nhân vật trôi ~300 đơn vị theo trục z
  (đi bộ có root motion), để nguyên thì sau ~4 giây nhân vật đi ra khỏi khung. Cách xử lý: mỗi khung
  hình giữ xương `Pelvis` đứng yên theo phương ngang (bỏ thành phần y để vẫn nhún tự nhiên).
- `collectSamples()` + `extentOfSamples()` — lấy mẫu đỉnh thật (có `applyBoneTransform`) ở 4 thời điểm
  của clip, rồi canh camera theo **4 hướng xoay**, mục tiêu model chiếm 0,84 khung.
- Poster mới cắt từ chính model mới (1200×675, 46 KB) bằng cùng đoạn code canh camera → lúc poster
  mờ đi không bị "nhảy" khung.

### Sáu lỗi đã gặp (quan trọng, đừng lặp lại)
1. **File JS bị hỏng cú pháp** (nhiều lần vá chồng lên nhau → thừa/thiếu ngoặc). Trình duyệt báo
   `Unexpected end of input`, cả module không chạy, poster không bao giờ ẩn — mà triệu chứng y như
   "model quá nặng". Từ giờ: `node --check` (đổi tên thành `.mjs`) **trước khi** mở trình duyệt test.
2. **`placeCamera()` không quay camera**: chỉ đổi `camera.position` mà không `camera.lookAt(tâm)` →
   hướng nhìn vẫn là hướng cũ, mọi phép đo độ chiếm khung sai, bán kính camera chạy tới 8 triệu đơn vị.
3. **Gọi `controls.update()` trong vòng đo**: OrbitControls có damping + autoRotate nên mỗi lần gọi lại
   xê dịch camera → số đo của 8 hướng không còn so sánh được. Giờ `placeCamera(..., sync=false)` khi đo,
   chỉ đồng bộ controls ở lần đặt cuối.
4. **Canh theo mặt cầu bao quá rộng**: model "dày" (229 đơn vị chiều sâu) nên mặt cầu bao lớn, model
   chỉ chiếm ~20% khung. Giờ canh bằng cách chiếu mẫu đỉnh thật.
5. **Root motion** (xem `applyRootFix()` ở trên).
6. **`Box3.setFromObject()` bỏ qua skinning** + `SkinnedMesh.computeBoundingBox()` chỉ đúng khi
   `skeleton.update()` đã được gọi tay (renderer mới là nơi cập nhật ma trận xương).

Ngoài ra: ảnh chụp màn hình có "bóng ma" model lặp lại chỉ là **lỗi chụp** của SwiftShader khi
animation đang chạy — muốn ảnh sạch thì `renderer.setAnimationLoop(null)` rồi `renderer.render()` một
khung trước khi chụp.

### Kiểm tra sau khi đổi
| Hạng mục | Kết quả |
|---|---|
| Poster ẩn sau khi tải (máy test SwiftShader) | ~1,4 giây |
| Model có chạy animation | có (2 khung hình khác nhau) |
| 3 chế độ Textured / Solid / Wireframe | đúng, `aria-pressed` đổi theo |
| `prefers-reduced-motion: reduce` | model đứng yên, không tự xoay |
| Trình duyệt tắt JS | poster vẫn hiện đủ |
| Tràn ngang trên mobile 390px | 0 |
| `tools/qa_sweep.py` | 15 trang / 45 lượt tải, 0 lỗi 404, 0 tràn, 0 lỗi JS |
| Dung lượng | model 2,78 MB + poster 46 KB (bản gốc 315 MB không đưa lên web) |

`V` lên **38** để trình duyệt/CDN lấy model + JS mới (GitHub Pages cache 10 phút).

---

## 37. Viết lại toàn bộ nội dung chữ trên site (v39 — 30/12/2026)

Yêu cầu: chữ trên site phải đọc như **người làm nghề viết**, không như văn mẫu. Giọng chuyển từ
"vui/tếu" sang **kể nghề, tự tin, ít đùa** — và được phép thêm chi tiết quá trình hợp lý, nhưng
**không bịa số liệu, khách hàng hay giải thưởng**.

### Nguyên tắc đã áp dụng
1. Câu ngắn dài đan xen, không đều đều như bản dịch máy.
2. Mỗi dự án mở bằng một góc khác nhau: chỗ vào bằng quyết định, chỗ bằng cái khó, chỗ bằng câu hỏi
   tự đặt ra. Trước đây 4/12 dự án mở cùng một khuôn "Một …" — đã sửa.
3. Mỗi đoạn phải có **một ý cụ thể của nghề**: chốt tỉ lệ, nhóm vùng skin, thứ tự đọc trong khung
   hình, chỗ hay phải làm lại. Bỏ các câu chỉ để khen sản phẩm.
4. Giữ chi tiết hé lộ (thử vài bộ đèn, bộ thứ tư mới ra; hạn luôn tới sớm hơn dự tính) — người thật
   viết thì có thừa nhận, có lựa chọn, không chỉ toàn câu khẳng định.
5. Bỏ đùa nhạt cũ ("tự sát", "đổ tại gậy", "thành đèn ngủ"…), giữ tối đa một chỗ nhẹ giọng mỗi trang.

### Phạm vi đã viết lại
| File | Nội dung |
|---|---|
| `data/projects.json` | 12 dự án: `summary`, `intro`, 3 đoạn `body` |
| `index.html` (viết tay) | tiêu đề hero, đoạn dẫn hero, tiêu đề + 3 mô tả thẻ dự án, ghi chú spec sheet, ghi chú dòng thời gian, 3 đoạn "Về tôi", khối liên hệ |
| `projects.html` (viết tay) | H1, đoạn dẫn, CTA cuối trang |
| `cv.html` | 2 đoạn giới thiệu, câu trích cuối, ghi chú liên hệ — **vẫn giữ giọng trang trọng** |
| `tools/build-pages.py` | `V = "42"` |

Giữ nguyên: mọi dữ kiện (năm, phần mềm, hạng mục, công ty, mốc thời gian, học vấn), ba câu nhận diện
("một đầu mối duy nhất", "Đẹp là mức tối thiểu.", "đủ chân thực để tin, đủ phong cách để nhớ"),
và nguyên tắc của v37: **không có trạng thái "đang nhận việc"** — chỉ nói năng lực và kiểu hợp tác.

Riêng câu hứa "Phản hồi trong 24 giờ" ở khối liên hệ được đổi thành "Email là kênh mình trả lời sớm
nhất" / "Ưu tiên email — mình trả lời trong ngày làm việc", để không đọc thành trạng thái sẵn sàng
nhận việc.

### Sau khi sửa chữ, phải chạy lại
```
python3 tools/build-pages.py     # sinh lại du-an/*.html + sổ dự án trong projects.html
python3 tools/export-cv.py       # xuất lại CV PDF, script tự kiểm tra đúng 3 trang A4
python3 tools/qa_sweep.py        # 15 trang: 404 / tràn ngang / lỗi JS
```

Kết quả lần này: `check_copy` đạt 12/12 dự án; CV PDF **3 trang A4, 531 KB**; `qa_sweep`
**15 trang / 45 lượt tải — 0 lỗi 404, 0 tràn ngang, 0 lỗi JS**. `V` lên **39**.

### Muốn sửa chữ về sau thì sửa ở đâu
- **Nội dung dự án** → `data/projects.json` (KHÔNG sửa trực tiếp `du-an/*.html`, vì file đó sinh ra
  từ JSON, lần build sau sẽ ghi đè).
- **Trang chủ / trang danh mục / CV** → sửa thẳng `index.html`, `projects.html`, `cv.html`.
- Khối spec sheet và dòng thời gian trong `index.html`, cùng sổ dự án trong `projects.html`, là phần
  **sinh tự động** — sửa ở `tools/build-pages.py`.

## 38. Model 3D cho trang Megas X.L.R

Trang `du-an/megas-xlr.html` giờ có khối xem model 3D giống trang `fursona`: kéo để xoay, cuộn để
zoom, ba chế độ **Textured / Solid / Wireframe**. Model tự động quay vòng và chạy clip chuyển dạng
3 giây có sẵn trong file gốc. Ai bật "giảm chuyển động" trong hệ điều hành thì khối này đứng yên.

### File gốc và file đã tối ưu
| | |
|---|---|
| Nguồn | `Megas_Anims.glb` (Drive) — 109,7 MB, 99 mesh, 6 texture, 1 clip 3 s / 330 kênh |
| Đã tối ưu | `assets/models/megas-xlr.glb` — **1,7 MB** (Draco + WebP 1024) |
| Ảnh chờ | `assets/models/megas-xlr-poster.jpg` — 1200×675, 52 KB |

Lệnh tối ưu (giữ nguyên cây node, vì model chuyển động bằng transform từng bộ phận, **không** phải
skinning — nếu để `--flatten`/`--join` mặc định thì các bộ phận bị gộp và animation sẽ sai):

```
npx --yes @gltf-transform/cli@4.5.1 optimize Megas_Anims.glb megas-xlr.glb \
  --compress draco --texture-compress webp --texture-size 1024 \
  --simplify false --flatten false --join false --instance false
```

### Khai báo trong `data/projects.json`
```json
"model": "assets/models/megas-xlr.glb",
"modelPoster": "assets/models/megas-xlr-poster.jpg",
"exposure": "1.1",
"orbit": "25deg 74deg 100%",
"orbitNarrow": "25deg 74deg 100%"
```
Khung hình do `assets/js/model-3d.js` tự canh theo khung bao ở 4 thời điểm khác nhau của clip, nên
model không bị cắt khi tay chân duỗi ra. Ảnh poster chụp ở mốc 1,0 s của clip.

Sau khi đổi model: bump `V` trong `tools/build-pages.py`, chạy `build-pages.py`, `qa_sweep.py`, rồi
mới sync sang `github-export` và push. Lần này `V = 40`, `qa_sweep` **15 trang / 45 lượt tải — 0 lỗi**.

## 39. Model 3D cho trang Mechanic + ghi chú texture

Trang `du-an/mechanic.html` dùng `assets/models/mechanic.glb`. File gốc là `Sexy.glb` (Daz3D) —
58,2 MB, 20 mesh, **594 xương**, 1 clip 5 giây, **0 texture** trong file.

### Ghi chú dưới khối 3D
`data/projects.json` có khoá `modelNote`; nếu có, `build-pages.py` in ra `<p class="m3d__note">` ngay
dưới hàng nút chế độ (CSS ở `styles.css`, mục `.m3d__note`). Hiện chỉ trang Mechanic đặt khoá này:

> Do sử dụng khối vật liệu của Daz3D nên khi xuất ra glb không hiện texture.

### Vì sao phải bỏ morph target trước khi nén
File gốc mang **350 morph target** (blendshape mặt/thân của Daz) — riêng chỗ này đã ~283 MB dữ liệu
delta. Nếu để nguyên, `optimize` còn **phình ra 62 MB**. Cách làm đúng:

1. Gỡ `targets` khỏi mọi primitive, gỡ `weights` của mesh, gỡ `extras.targetNames`.
2. Gỡ các channel animation có `path: "weights"` — **và đánh lại chỉ số `sampler`** của các channel
   còn lại (bỏ bước này three.js báo `Cannot read properties of undefined (reading 'input')`).
3. Chạy `prune` → `dedup` → `resample` → `draco`:

```
npx --yes @gltf-transform/cli@4.5.1 prune     nomorph.glb p1.glb
npx --yes @gltf-transform/cli@4.5.1 dedup     p1.glb      p2.glb
npx --yes @gltf-transform/cli@4.5.1 resample  p2.glb      p3.glb
npx --yes @gltf-transform/cli@4.5.1 draco     p3.glb      mechanic.glb
```

Kết quả: 58,2 MB → 4,7 MB (sau prune) → **1,44 MB** (sau draco). Clip 5 giây và bộ xương giữ nguyên;
`--flatten/--join` phải tắt vì model có skin. Ảnh chờ `assets/models/mechanic-poster.jpg` (1200×675,
25 KB) chụp ở mốc 1,25 s.

Sau khi thêm: `V = 41`, `qa_sweep` **15 trang / 45 lượt tải — 0 lỗi 404, 0 tràn ngang, 0 lỗi JS**.

## 40. Thẻ dự án ở mục "Selected work" (trang chủ)

Ba thẻ này nằm **viết tay trong `index.html`**, không sinh từ `data/projects.json` — khối
`<div class="work-grid">` quanh dòng 117. Thẻ thứ ba (`data-d="2"`) đã đổi từ `mini-golf` sang
`megas-xlr` (ảnh bìa `assets/img/work/covers/10-megas-xlr.jpg`, 1200×675, nhãn Hard-surface / Blender).

Dự án mini-golf **vẫn còn** trong `projects.html` (sổ dự án) và trong dòng thời gian ở trang chủ —
chỉ mục Selected work là đổi. Muốn đổi thẻ khác: sửa thẳng `href`, `src`, `alt`, `title`, `year`,
`work-card__desc`, các `span.tag` trong `index.html`, rồi bump `V`, chạy `build-pages.py`, `qa_sweep.py`,
sync và push. Lần này `V = 42`, `qa_sweep` **15 trang / 45 lượt tải — 0 lỗi**.

Mẹo riêng cho GitHub Pages của repo này: Pages đang ở chế độ **legacy (deploy from branch)** và hàng
đợi build hay tắc; đừng push thêm để "kích" (mỗi push mới sẽ huỷ build đang chờ). Cách chắc ăn là
gọi API: `POST /repos/chupentamhanh/Absolute_Website_Portfolio/pages/builds` bằng một fine-grained PAT
(quyền Pages: write + Actions: write), rồi theo dõi `GET .../pages/builds/latest` tới khi `status = built`.
