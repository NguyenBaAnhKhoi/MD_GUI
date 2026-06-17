# 🗂️ MD_GUI — MarkItDown Studio

> Giao diện đồ họa (GUI) tiện lợi để chuyển đổi tài liệu sang Markdown, xây dựng trên thư viện [MarkItDown](https://github.com/microsoft/markitdown) của Microsoft.

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python)](https://www.python.org/)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey)](https://github.com/NguyenBaAnhKhoi/MD_GUI)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](./LICENSE)
[![GitHub](https://img.shields.io/badge/GitHub-NguyenBaAnhKhoi-black?logo=github)](https://github.com/NguyenBaAnhKhoi/MD_GUI)

---

## 📋 Mục lục

- [Giới thiệu](#-giới-thiệu)
- [Tính năng](#-tính-năng)
- [Định dạng hỗ trợ](#-định-dạng-hỗ-trợ)
- [Yêu cầu hệ thống](#-yêu-cầu-hệ-thống)
- [Cài đặt thư viện](#-cài-đặt-thư-viện)
- [Cách sử dụng](#-cách-sử-dụng)
- [Cách hoạt động](#-cách-hoạt-động)
- [Xử lý tình huống lỗi thường gặp](#-xử-lý-tình-huống-lỗi-thường-gặp)
- [Cấu trúc thư mục](#-cấu-trúc-thư-mục)
- [Giấy phép](#-giấy-phép)

---

## 🌟 Giới thiệu

**MD_GUI** là một ứng dụng desktop giao diện đồ họa (Tkinter) giúp bạn **chuyển đổi các loại tài liệu phổ biến sang định dạng Markdown** một cách nhanh chóng mà không cần dùng dòng lệnh.

Dự án này phù hợp để:
- Chuẩn bị tài liệu cho các mô hình ngôn ngữ lớn (LLM / AI)
- Chuyển đổi hàng loạt file tài liệu sang Markdown
- Xem trước kết quả trực tiếp trong giao diện trước khi lưu

---

## ✨ Tính năng

| Tính năng | Mô tả |
|---|---|
| 📂 Kéo-thả / Duyệt file | Chọn file qua hộp thoại hoặc nhập đường dẫn |
| 👁️ Xem trước Markdown | Xem kết quả ngay trong cửa sổ trước khi lưu |
| 💾 Lưu file | Lưu kết quả ra file `.md` |
| 📋 Sao chép | Copy toàn bộ nội dung Markdown vào clipboard |
| 🌙 Giao diện tối (Dark Theme) | Thiết kế theo phong cách Catppuccin Mocha |
| 🔄 Chuyển đổi nền | Xử lý tách biệt (thread riêng), không treo giao diện |
| 📁 Chọn thư mục xuất | Tùy chọn thư mục lưu kết quả mặc định |

---

## 📄 Định dạng hỗ trợ

| Loại file | Phần mở rộng |
|---|---|
| PDF | `.pdf` |
| Word | `.docx` |
| PowerPoint | `.pptx` |
| Excel | `.xlsx`, `.xls` |
| Hình ảnh | `.jpg`, `.jpeg`, `.png`, `.gif`, `.webp` |
| HTML | `.html`, `.htm` |
| CSV / JSON / XML | `.csv`, `.json`, `.xml` |
| Văn bản thuần | `.txt`, `.md` |
| EPub | `.epub` |
| File nén | `.zip` |

> **Ghi chú:** Một số định dạng yêu cầu cài thêm thư viện tùy chọn (xem phần [Cài đặt thư viện](#-cài-đặt-thư-viện)).

---

## ⚙️ Yêu cầu hệ thống

- **Python:** 3.9 hoặc cao hơn (khuyến nghị 3.10+)
- **Hệ điều hành:** Windows 10/11, Linux, macOS
- **RAM:** Tối thiểu 512 MB (khuyến nghị 1 GB+)
- **Dung lượng:** ~200 MB (bao gồm thư viện)

---

## 📦 Cài đặt thư viện

### Bước 1 — Clone repository

```bash
git clone https://github.com/NguyenBaAnhKhoi/MD_GUI.git
cd MD_GUI
```

### Bước 2 — Tạo môi trường ảo (khuyến nghị)

```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# Linux / macOS
python3 -m venv .venv
source .venv/bin/activate
```

### Bước 3 — Chạy script cài đặt tự động

```bash
python setup.py
```

Script `setup.py` sẽ tự động:
- Kiểm tra phiên bản Python
- Cài đặt gói `markitdown` cục bộ từ thư mục `packages/`
- Cài đặt gói `markitdown-ocr` (nếu có)
- Xác minh cài đặt thành công
- Tạo file launcher (`Chay_Giao_Dien.bat` / `chay_giao_dien.sh`)

### Bước 4 — Cài thêm thư viện tùy chọn (nếu cần)

```bash
# Cài tất cả định dạng (khuyến nghị)
pip install -e "packages/markitdown[all]"

# Hoặc chỉ cài định dạng bạn cần
pip install -e "packages/markitdown[pdf]"          # PDF
pip install -e "packages/markitdown[docx]"         # Word
pip install -e "packages/markitdown[pptx]"         # PowerPoint
pip install -e "packages/markitdown[xlsx]"         # Excel
pip install -e "packages/markitdown[xls]"          # Excel cũ
pip install -e "packages/markitdown[epub]"         # EPub
```

> **Không cần cài thêm gì cho Tkinter** — đã có sẵn trong Python chuẩn trên Windows.
> Trên Linux/macOS cần: `sudo apt install python3-tk` (Ubuntu) hoặc `brew install python-tk` (macOS).

---

## 🚀 Cách sử dụng

### Cách 1 — Chạy bằng file Launcher (Windows)

Double-click vào file:

```
Chay_Giao_Dien.bat
```

### Cách 2 — Chạy bằng lệnh Python

```bash
# Nếu dùng môi trường ảo
.venv\Scripts\activate      # Windows
source .venv/bin/activate   # Linux/macOS

python gui.py
```

### Cách 3 — Chạy trực tiếp trên Linux/macOS

```bash
chmod +x chay_giao_dien.sh
./chay_giao_dien.sh
```

### Hướng dẫn trong giao diện

1. **Chọn file đầu vào**: Nhấn nút **"📂 Chọn File"** hoặc nhập đường dẫn trực tiếp
2. **Chọn thư mục lưu** *(tùy chọn)*: Nhấn **"📁 Thư mục"** để chọn nơi lưu file kết quả
3. **Chuyển đổi**: Nhấn **"⚡ Chuyển đổi"** và chờ thanh tiến trình hoàn thành
4. **Xem kết quả**: Nội dung Markdown xuất hiện trong ô xem trước bên phải
5. **Lưu file**: Nhấn **"💾 Lưu File"** hoặc **"📋 Copy"** để sao chép vào clipboard

---

## 🔧 Cách hoạt động

```
[File đầu vào]
      |
      v
[gui.py — Giao diện Tkinter]
      |  Người dùng nhấn "Chuyển đổi"
      v
[Thread riêng biệt]  <-- Không làm đứng giao diện
      |
      v
[MarkItDown Engine]  <-- packages/markitdown/src/markitdown/
      |  Phân tích định dạng file
      |  Gọi converter tương ứng (PDF, DOCX, XLSX...)
      v
[Nội dung Markdown]
      |
      +---> Hiển thị trong ô xem trước (GUI)
      +---> Lưu ra file .md (nếu người dùng chọn lưu)
```

**Luồng xử lý chi tiết:**

1. **Phát hiện định dạng**: MarkItDown tự động nhận diện loại file dựa trên phần mở rộng và MIME type.
2. **Chọn Converter**: Gọi converter phù hợp (`PdfConverter`, `DocxConverter`, `PptxConverter`, v.v.).
3. **Chạy nền**: Quá trình chuyển đổi chạy trên một `Thread` riêng biệt, giao diện vẫn phản hồi bình thường.
4. **Cập nhật UI**: Sau khi xong, kết quả được trả về luồng chính qua `root.after()` của Tkinter để cập nhật giao diện an toàn.

---

## 🛠️ Xử lý tình huống lỗi thường gặp

### ❌ Lỗi: `ModuleNotFoundError: No module named 'markitdown'`

**Nguyên nhân:** Gói `markitdown` chưa được cài vào môi trường Python hiện tại.

**Giải pháp:**
```bash
# Đảm bảo đang trong thư mục dự án và đã kích hoạt venv
python setup.py

# Hoặc cài thủ công
pip install -e "packages/markitdown"
```

---

### ❌ Lỗi: `No module named 'tkinter'`

**Nguyên nhân:** Tkinter chưa được cài trên Linux/macOS.

**Giải pháp:**
```bash
# Ubuntu / Debian
sudo apt-get install python3-tk

# macOS (Homebrew)
brew install python-tk@3.11   # thay 3.11 bằng phiên bản Python của bạn
```

---

### ❌ Lỗi: `pdfminer` hoặc lỗi khi chuyển đổi PDF

**Nguyên nhân:** Thiếu thư viện xử lý PDF.

**Giải pháp:**
```bash
pip install -e "packages/markitdown[pdf]"
```

---

### ❌ Lỗi: `python-docx` hoặc lỗi khi chuyển đổi DOCX

**Nguyên nhân:** Thiếu thư viện xử lý Word.

**Giải pháp:**
```bash
pip install -e "packages/markitdown[docx]"
```

---

### ❌ Lỗi: `openpyxl` hoặc lỗi khi chuyển đổi Excel

**Nguyên nhân:** Thiếu thư viện xử lý Excel.

**Giải pháp:**
```bash
pip install -e "packages/markitdown[xlsx]"
```

---

### ❌ File ảnh không có nội dung hoặc trống

**Nguyên nhân:** Chuyển đổi ảnh chỉ lấy metadata EXIF. Để nhận diện văn bản (OCR) cần dùng LLM.

**Giải pháp:** Tính năng OCR nâng cao yêu cầu API key OpenAI — không bắt buộc cho tính năng cơ bản.

---

### ❌ Giao diện không mở được / crash ngay khi khởi động

**Kiểm tra:**
```bash
# Kiểm tra Python version
python --version

# Kiểm tra cài đặt markitdown
python -c "from markitdown import MarkItDown; print('OK')"

# Chạy trực tiếp để xem lỗi
python gui.py
```

---

### ❌ File `.bat` báo lỗi "python not found"

**Nguyên nhân:** Python chưa được thêm vào PATH hoặc môi trường ảo chưa được kích hoạt.

**Giải pháp:**
1. Chạy lại `python setup.py` để tái tạo file `.bat`
2. Hoặc mở PowerShell, kích hoạt venv rồi chạy `python gui.py`

---

## 📁 Cấu trúc thư mục

```
MD_GUI/
├── gui.py                    <- Giao diện đồ họa chính (Tkinter)
├── setup.py                  <- Script cài đặt tự động
├── Chay_Giao_Dien.bat        <- Launcher Windows (tự động tạo)
├── chay_giao_dien.sh         <- Launcher Linux/macOS (tự động tạo)
├── LICENSE                   <- Giấy phép MIT
├── README.md                 <- Tài liệu này
├── .gitignore                <- Danh sách file bỏ qua Git
├── packages/
│   ├── markitdown/           <- Thư viện MarkItDown (nguồn: Microsoft, MIT)
│   │   └── src/markitdown/   <- Mã nguồn thư viện
│   └── markitdown-ocr/       <- Plugin OCR (tùy chọn)
└── .venv/                    <- Môi trường ảo Python (bỏ qua Git)
```

---

## 📜 Giấy phép

Dự án này được phân phối theo giấy phép **MIT**. Xem chi tiết tại file [LICENSE](./LICENSE).

Giao diện GUI, script cài đặt (`setup.py`, `gui.py`) được phát triển bởi **[NguyenBaAnhKhoi](https://github.com/NguyenBaAnhKhoi)**.

Thư viện `markitdown` trong thư mục `packages/` là phần mềm mã nguồn mở của **Microsoft Corporation** và cũng được phân phối theo giấy phép MIT.

---

<div align="center">

Made with love by [NguyenBaAnhKhoi](https://github.com/NguyenBaAnhKhoi)

</div>
