import pandas as pd

# 1. Baca data dari file CSV
df = pd.read_csv('data.csv')

# 2. Lakukan analisa sederhana (Contoh: Menghitung Total Pendapatan)
df['Total_Pendapatan'] = df['Harga'] * df['Terjual']

# 3. Ubah dataframe Pandas menjadi format tabel HTML
tabel_html = df.to_html(classes='table table-bordered', index=False)

# 4. Bungkus dengan struktur HTML dasar agar rapi
html_content = f"""
<!DOCTYPE html>
<html>
<head>
    <title>Hasil Analisa Data</title>
    <style>
        body {{ font-family: Arial, sans-serif; padding: 50px; background-color: #f4f4f9; }}
        table {{ border-collapse: collapse; width: 50%; margin-top: 20px; background-color: white; }}
        th, td {{ border: 1px solid #ddd; padding: 12px; text-align: left; }}
        th {{ background-color: #4CAF50; color: white; }}
    </style>
</head>
<body>
    <h1>Laporan Analisa Data Sederhana</h1>
    <p>Aplikasi ini di-generate oleh Python dan disajikan oleh HTTPD (Apache) di Docker.</p>
    {tabel_html}
</body>
</html>
"""

# 5. Simpan hasilnya ke dalam file index.html
with open('index.html', 'w') as f:
    f.write(html_content)

print("Analisa selesai, file index.html berhasil dibuat!")