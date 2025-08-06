# Gunakan image Python resmi
FROM python:3.10-slim

# Buat direktori kerja
WORKDIR /app

# Salin file ke container
COPY . /app

# Install dependensi
RUN pip install --no-cache-dir -r requirements.txt

# Expose port 80
EXPOSE 80

# Jalankan aplikasi
CMD ["python", "app.py"]
