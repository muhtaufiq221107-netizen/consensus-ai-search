# Consensus AI — Mesin Pencari Jurnal Ilmiah Berbasis AI

Platform mesin pencari riset ilmiah terinspirasi dari **Consensus.app** yang terhubung langsung (*real-time*) ke jutaan publikasi ilmiah melalui **OpenAlex (250M+)**, **Europe PMC / PubMed (44M+)**, dan **Crossref (150M+)**.

## Menjalankan Lokal (Laptop)

```powershell
python app.py
```

Lalu buka browser ke `http://127.0.0.1:5050`.

## Agar Server Tetap Hidup 24/7 Saat Laptop Mati & Bisa Diakses Seluruh Dunia

> **Penting:** Server yang hanya berjalan di laptop pribadi pasti ikut berhenti ketika laptop dimatikan. Agar website tetap online 24/7 saat laptop mati dan dapat diakses oleh siapa saja di seluruh dunia (dengan URL HTTPS publik), project ini sudah dilengkapi konfigurasi siap-deploy ke layanan **Cloud Hosting** (`Procfile`, `render.yaml`, `Dockerfile`, `wsgi.py`).

### Opsi 1: Deploy Gratis ke Render.com (Paling Mudah)
1. Upload folder proyek ini ke repository **GitHub** Anda.
2. Buka [render.com](https://render.com) → **New +** → **Web Service** (atau **Blueprint** karena file `render.yaml` sudah tersedia).
3. Hubungkan ke repository GitHub Anda.
4. Render otomatis menjalankan:
   - Build: `pip install -r requirements.txt`
   - Start: `gunicorn wsgi:app --bind 0.0.0.0:$PORT --workers 2 --threads 4 --timeout 120`
5. Setelah selesai, Anda langsung mendapatkan URL publik `https://nama-app-anda.onrender.com` yang aktif 24/7 meski laptop dimatikan dan bisa dibuka dari seluruh dunia.

### Opsi 2: Deploy ke Railway / Fly.io / Cloud Run (Menggunakan Dockerfile)
Project ini juga sudah memiliki `Dockerfile` dan `Procfile` siap pakai untuk **Railway**, **Fly.io**, **Hugging Face Spaces**, maupun **VPS Ubuntu**.
