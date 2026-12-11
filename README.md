# Latihan CI/CD — Minggu 12

Contoh proyek Python untuk mempraktikkan pre-commit, lint, formatting, unit
test, coverage gate, dan GitHub Actions.

## Persiapan lokal

Python 3.11 dan Git diperlukan. Dari root proyek, buat virtual environment dan
pasang dependensi:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
pre-commit install
```

Jika perintah `py` tidak tersedia, pilih Python 3.11 dari instalasi Python
lokal untuk membuat virtual environment.

## Menjalankan pemeriksaan

```powershell
pre-commit run --all-files
ruff check .
black --check .
pytest --cov=main --cov-report=term-missing --cov-fail-under=80
```

Coverage minimum 80% juga ditetapkan pada `.coveragerc`. Pipeline menghasilkan
`coverage.xml` sebagai artefak untuk pemeriksaan.

## Ringkasan CI

Workflow `.github/workflows/ci.yml` berjalan pada push ke `main` dan setiap pull
request menuju `main`. Job `quality` memasang dependensi, menjalankan
pre-commit, Ruff, Black, serta pytest dengan coverage gate 80%. Pull request
yang gagal pada salah satu pemeriksaan seharusnya tidak digabungkan setelah
branch protection diaktifkan.

Integrasi Codecov bersifat opsional. Pipeline ini menegakkan ambang coverage
secara langsung lewat pytest, tanpa memerlukan token layanan eksternal.

## Author

- Nama: Irzal Amru Alqahtani
- NIM: E41251558
- Repository GitHub: tambahkan tautan setelah repository dibuat dan dipush.
