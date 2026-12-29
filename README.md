# Portfolio 3D — Phan Thanh Tú

Website portfolio cá nhân (tiếng Việt) của **Phan Thanh Tú**, 3D artist tại Hà Nội.
Site tĩnh 100%: HTML + CSS + JavaScript thuần, **không cần build, không cần Node, không cần database**.
Mở là chạy.

- 15 trang: trang chủ, danh mục dự án, 12 trang dự án, trang CV
- 12 dự án, **35 clip video** + bộ ảnh render
- Toàn bộ video đã nén cho web: 960×540, 24 fps, tiếng AAC — cả site nặng **~51 MB**

---

## 1. Chạy thử trên máy

Cần **Python 3** (có sẵn trên macOS/Linux; Windows tải ở python.org).

```bash
# đứng ở thư mục gốc của repo
python3 -m http.server 8000
```

Mở <http://localhost:8000>.

> Không mở trực tiếp file `index.html` bằng cách double-click: trang dự án đọc dữ liệu từ
> `data/projects.json` nên cần một web server nội bộ (lệnh trên). Chỉ cần nhớ một câu:
> **luôn chạy `python3 -m http.server 8000` rồi mở localhost:8000.**

---

## 2. Cấu trúc thư mục

```
.
├── index.html            Trang chủ (giới thiệu, dự án nổi bật, spec sheet, dòng thời gian, liên hệ)
├── projects.html         Danh mục 12 dự án (có bộ lọc + ảnh xem trước bên phải)
├── cv.html               Trang CV (in ra PDF)
├── du-an/                12 trang chi tiết dự án — SINH TỰ ĐỘNG, đừng sửa tay
├── data/projects.json    ★ NGUỒN DỮ LIỆU CHÍNH: toàn bộ chữ + ảnh + video của 12 dự án
├── assets/
│   ├── video/<dự án>/    Video bản web + poster
│   ├── img/work/         Ảnh bìa, ảnh gallery, poster video
│   ├── fonts/            Font self-host (Roboto + Roboto Mono)
│   └── models/           File .glb dùng cho thử nghiệm model-viewer
├── styles.css            Toàn bộ CSS (biến màu, brass system, responsive)
├── app.js                JS: menu, lightbox, lọc dự án, lazy-load video
├── tools/                Script Python hỗ trợ (build trang, xuất CV, nén video, QA)
├── vendor/               Thư viện ngoài (nếu có)
├── HUONG-DAN.md          ★ Nhật ký 27 vòng làm việc: mọi quyết định, công thức nén, cách sửa
├── .nojekyll             Để GitHub Pages không xử lý qua Jekyll
├── .gitignore
└── .gitattributes
```

---

## 2b. Làm việc ở session / máy khác

Repo này **tự chứa đủ** để một session mới (hoặc máy khác, hoặc một AI agent khác) mở lên là chạy
được ngay — không cần hỏi lại gì:

```bash
git clone https://github.com/chupentamhanh/Absolute_Website_Portfolio.git
cd Absolute_Website_Portfolio
./tools/preview.sh          # macOS/Linux  ·  Windows: tools\preview.bat
# hoặc: python3 -m http.server 8000 --bind 0.0.0.0
```

- **`AGENTS.md`** — hướng dẫn dành cho AI agent/session mới: cách chạy preview, quy tắc nội dung,
  ngân sách dung lượng, cách nén video, cách kiểm tra, cách deploy. Đưa session mới đọc file này
  là nó làm đúng ngay từ đầu.
- **`HUONG-DAN.md`** — nhật ký 30 vòng làm việc: vì sao mỗi thứ lại như hiện tại.
- Nếu làm trong sandbox có preview (như Arena): nhớ chạy server với `--bind 0.0.0.0` và để process
  chạy nền, rồi mở bằng URL preview của nền tảng.
- Sau khi sửa xong: `git add . && git commit -m "…" && git push` → GitHub Pages tự cập nhật sau ~1 phút.

---

## 3. Sửa nội dung (chữ, ảnh, video)

**Mọi thứ thuộc về dự án nằm trong `data/projects.json`.** Mỗi dự án là một object:

| Trường | Ý nghĩa |
|---|---|
| `slug` | tên file trang: `du-an/<slug>.html` |
| `title`, `year`, `cat`, `catLabel` | tiêu đề, năm, hạng mục (dùng cho bộ lọc) |
| `form`, `software`, `tags` | hình thức, phần mềm, nhãn |
| `cover`, `coverAlt` | ảnh bìa ở danh mục |
| `summary` | một câu, dùng cho thẻ dự án và thẻ meta SEO |
| `intro` | **lời mở đầu** hiện ngay dưới tiêu đề trang dự án (≥ 100 ký tự) |
| `body` | **mô tả chi tiết**, mảng các đoạn văn (≥ 2 đoạn, mỗi đoạn ≥ 80 ký tự) |
| `gallery` | mảng `{src, caption, alt}` — bộ ảnh |
| `videos` | mảng `{src, poster, ratio, mode, badge, caption}` — `mode` để `"full"` cho player lớn |

Sửa xong, **chạy lại bộ sinh trang**:

```bash
python3 tools/build-pages.py
```

Lệnh này ghi lại `du-an/*.html`, khối danh sách trong `projects.html`, và spec sheet + dòng thời
gian trong `index.html`. Nó cũng **kiểm tra copy**: dự án nào thiếu lời mở đầu hoặc mô tả quá ngắn
thì dừng và báo tên — nhờ vậy không có trang nào ra đời ở dạng nửa vời.

Trang chủ (`index.html`), danh mục (`projects.html`) và CV (`cv.html`) có phần chữ viết tay; sửa
trực tiếp trong file. Phần nằm giữa `<!--SPEC:START--> … <!--SPEC:END-->`, `<!--TIMELINE:…-->`,
`<!--GRID:…-->` là do script sinh, đừng sửa tay.

### Quy tắc nội dung đang áp dụng
- Mỗi ảnh chỉ xuất hiện **một lần** trên toàn site (không dùng lại ảnh của dự án này cho dự án khác).
- Ảnh bìa luôn nằm trên cùng trang dự án; media bên dưới mới là video/ảnh gallery.
- Giọng văn: tiếng Việt, ngôi "mình", đời thường và có chút tự trào. CV giữ giọng trang trọng.

---

## 4. Thêm một video mới

Cần **ffmpeg** (không kèm trong repo): `brew install ffmpeg` (macOS) · `winget install ffmpeg` (Windows) · `sudo apt install ffmpeg` (Linux).

**a. Nén video** — công thức đang dùng cho cả site (rộng 960 px, 24 fps, bitrate theo độ dài):

```bash
# clip ≤ 30 giây
ffmpeg -y -i input.mp4 -vf "scale=960:-2:flags=lanczos,fps=24,setsar=1" \
  -c:v libx264 -profile:v high -b:v 430k -maxrate 580k -bufsize 2M -preset veryfast \
  -pix_fmt yuv420p -c:a aac -b:a 40k -ac 1 -movflags +faststart assets/video/<dự án>/<slug>.mp4

# 30–75 giây: -b:v 300k -maxrate 420k  ·  trên 75 giây: -b:v 220k -maxrate 320k
# clip dọc: thay scale bằng  "scale=-2:960:flags=lanczos"
```

Ảnh poster (khung hình đại diện khi chưa bấm play):

```bash
ffmpeg -y -ss 3 -i assets/video/<dự án>/<slug>.mp4 -frames:v 1 \
  -vf "scale=720:-2,setsar=1" -q:v 4 assets/img/work/<dự án>/<slug>-poster.jpg
```

**b. Thêm vào `data/projects.json`** trong mảng `videos` của dự án:

```json
{
  "src": "assets/video/<dự án>/<slug>.mp4",
  "poster": "assets/img/work/<dự án>/<slug>-poster.jpg",
  "ratio": "16/9",
  "mode": "full",
  "badge": "1:45 · có tiếng",
  "caption": "Tên clip — mô tả ngắn"
}
```

**c. Chạy `python3 tools/build-pages.py`** rồi F5.

**Ngân sách dung lượng (quan trọng khi deploy):** cả site nên ở **dưới 50 MB**, mỗi file **dưới
10 MB** — đó là mức Netlify khuyến nghị cho upload kéo–thả. Thêm clip nặng thì siết lại vài clip
dài bằng `tools/shrink-long.py`, hoặc dùng `tools/rencode-all.py` để nén lại toàn bộ.

---

## 5. Kiểm tra trước khi đưa lên mạng

```bash
python3 tools/qa_sweep.py     # mở 15 trang × 3 khổ (1440 / 1024 / 390): 404, tràn ngang, lỗi JS
```

Cần Playwright: `pip install playwright && playwright install chromium`.

Kết quả tốt phải là `404/requestfail: 0`, `overflow: 0`, `js errors: 0`.

Xuất lại CV PDF (đúng 3 trang A4):

```bash
python3 tools/export-cv.py
```

---

## 6. Đưa lên mạng

### Cách 1 — Netlify Drop (nhanh nhất, không cần tài khoản để thử)

```bash
# tạo bản deploy gọn (bỏ assets/models, vendor, tools — không cần cho web)
mkdir -p site-deploy
tar -cf - --exclude=assets/models --exclude=vendor --exclude=tools . | tar -xf - -C site-deploy
```

Mở <https://app.netlify.com/drop> → kéo **cả thư mục `site-deploy`** vào → nhận link
`…netlify.app` → bấm **Claim / Sign in to keep it** trong vòng 1 giờ (không thì Netlify xoá).
Bản hiện tại: **~50 MB, 165 file, file lớn nhất 7,9 MB** — đúng ngưỡng an toàn.

### Cách 2 — GitHub Pages (miễn phí, cập nhật bằng `git push`)

1. Đẩy repo lên GitHub (mục 7 bên dưới).
2. Vào repo → **Settings → Pages** → *Source*: **Deploy from a branch** → Branch: **main**, thư mục **/ (root)** → Save.
3. Vài phút sau site lên ở `https://<tên-tài-khoản>.github.io/<tên-repo>/`.

Repo đã có `.nojekyll` nên `assets/`, `du-an/` được phục vụ nguyên vẹn.

> Lưu ý: GitHub Pages của repo **public** thì ai cũng xem được source. Muốn source riêng tư mà vẫn
> có link công khai thì dùng Netlify Drop (cách 1) hoặc nối Netlify với repo private.

---

## 7. Đưa repo này lên GitHub

### Cách A — dùng GitHub Desktop (không cần gõ lệnh)

1. Tải **GitHub Desktop** → đăng nhập.
2. **File → Add local repository** → chọn thư mục này. Nếu nó báo chưa phải repo, chọn
   **create a repository** tại đây.
3. Bấm **Publish repository** → đặt tên (ví dụ `portfolio-3d`) → **Publish**.

### Cách B — dòng lệnh

Tạo repo trống trên GitHub trước (nút **New repository**, **đừng** tick "Add a README"), rồi:

```bash
cd <thư-mục-này>
git init
git add .
git commit -m "Portfolio 3D — bản đầu tiên"
git branch -M main
git remote add origin https://github.com/<tài-khoản>/<tên-repo>.git
git push -u origin main
```

Nếu repo tạo ra đã có sẵn README, dùng `git pull --rebase origin main` trước khi push, hoặc
`git push -u origin main --force` nếu chắc chắn muốn ghi đè.

**Từ lần sau, mỗi khi sửa xong:**

```bash
git add .
git commit -m "Mô tả ngắn việc vừa làm"
git push
```

### Về dung lượng
- File lớn nhất trong repo: **7,9 MB** (`assets/video/audio-visualization/find-myself.mp4`) — dưới
  mức 50 MB mà GitHub cảnh báo và rất xa mức 100 MB bị chặn. **Không cần Git LFS.**
- **Không** đưa lên repo: bản gốc video (Drive), `_video-master/`, `_archive-media/`, `shots/`,
  `site-deploy/`, file `ffmpeg` — `.gitignore` đã chặn sẵn.

---

## 8. Nếu quay lại nhờ AI/người khác sửa tiếp

Đưa họ **`HUONG-DAN.md`** — trong đó có 27 mục ghi lại từng vòng làm việc: quyết định thiết kế,
công thức nén video, các lỗi đã gặp và cách xử lý, vị trí từng thứ. Đọc mục 15–27 là hiểu toàn bộ
cách site đang vận hành.

---

## 9. Bản quyền

Nội dung, hình ảnh, video và chữ trong repo này thuộc về **Phan Thanh Tú**. Không dùng lại cho mục
đích khác khi chưa có sự đồng ý.
