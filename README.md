# OCR SaaS (FastAPI + Tesseract + MinIO)

A classroom-friendly OCR micro‑SaaS that converts **images → text**, stores both the original image and extracted text in a **MinIO (S3‑compatible)** bucket, and presents a **clean web UI**.

## Stack
- **FastAPI** + Jinja templates
- **Tesseract OCR** via `pytesseract`
- **MinIO** for object storage (`boto3` S3 client)
- **Docker Compose** (Windows-friendly)

---

## 1) Prerequisites

- **Docker Desktop** installed and running (Windows 10/11)
- ~3–4 GB free disk
- No other local apps using ports **8080**, **9000**, **9001**

---

## 2) Quick Start (4 commands)

```bash
# 1) Unzip and enter folder
unzip ocr-saas-starter-v1.zip && cd ocr-saas-starter-v1

# 2) Create .env from example (you can keep defaults)
cp .env.example .env

# 3) Build + run
docker compose up -d --build

# 4) Open the app
# Web UI:        http://localhost:8080
# MinIO Console: http://localhost:9001  (user/pass from .env)
```

> First boot will download images and build the Python container (a few minutes).

---

## 3) Usage

1. Open **http://localhost:8080**
2. **Upload** a PNG/JPEG. The app runs OCR and saves:
   - `items/<id>/<original-filename>` (original image)
   - `items/<id>/ocr.txt` (extracted text)
   - `items/<id>/meta.json` (metadata used by the UI)
3. Click an item to **preview** the image and **copy/download** the text.
4. To browse objects directly, open **MinIO Console**: http://localhost:9001

All objects live in the bucket defined by `S3_BUCKET` (default: `ocr-uploads`).

---

## 4) Project Structure

```
ocr-saas-starter-v1/
├─ backend/
│  ├─ Dockerfile
│  ├─ requirements.txt
│  └─ app/
│     ├─ main.py
│     ├─ config.py
│     ├─ storage.py
│     ├─ ocr.py
│     ├─ templates/
│     │  ├─ base.html
│     │  ├─ index.html
│     │  └─ detail.html
│     └─ static/
│        └─ logo.svg
├─ init/
│  └─ (bucket setup handled by compose `setup` service)
├─ .env.example
└─ docker-compose.yml
```

---

## 5) Common Tasks

- **Change bucket name**: edit `.env` `S3_BUCKET` then `docker compose up -d`
- **Reset everything**:
  ```bash
  docker compose down -v   # WARNING: deletes MinIO data volume
  ```
- **Health checks**:
  - App: `http://localhost:8080/healthz` → `ok`
  - MinIO live probe: container health must be healthy

---

## 6) Notes & Extensions (for students)

- Add support for **PDF → images → OCR** (use `pdf2image` or `poppler-utils`).
- Add dropdown to select **OCR language** (install `tesseract-ocr-<lang>` in Dockerfile).
- Replace UI CDN with **local Tailwind build** for offline demos.
- Add a small **SQLite** to track users/tenants for true “SaaS” flavor.
- Generate **presigned upload URLs** and build a pure front-end uploader.

---

## 7) Troubleshooting (Windows)

- If ports busy, change `8080/9000/9001` in `docker-compose.yml`.
- If images with Urdu aren’t recognized, you need `tesseract-ocr-urd` and proper fonts.
- If MinIO console is blank, refresh after a minute; first-time init may take a bit.

Happy building! 🚀
