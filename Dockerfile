# Tahap 1: Menggunakan Python untuk menganalisa data
FROM python:3.9-slim AS penganalisa
WORKDIR /app
# Salin file yang dibutuhkan
COPY requirements.txt .
COPY data.csv .
COPY analisa.py .
# Install library dan jalankan script
RUN pip install -r requirements.txt
RUN python analisa.py

# Tahap 2: Menggunakan HTTPD (Apache) untuk web server
FROM httpd:alpine
# Ambil hasil file index.html dari "Tahap 1" dan taruh di folder web Apache
COPY --from=penganalisa /app/index.html /usr/local/apache2/htdocs/

# Buka port 80 (Port bawaan HTTPD)
EXPOSE 80