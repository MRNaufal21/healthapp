from flask import Flask, render_template
import pymysql

app = Flask(__name__)

# Ganti sesuai konfigurasi RDS kamu
db = pymysql.connect(
    host='ecommerce-db.cfwwce64e08y.ap-southeast-2.rds.amazonaws.com',
    user='admin',
    password='deargod21_',
    database='produk_db',
    port=3306
)

@app.route('/')
def index():
    cursor = db.cursor()
    cursor.execute("SELECT nama, harga, gambar_url FROM produk")
    produk = cursor.fetchall()
    return render_template('index.html', produk=produk)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=80)
