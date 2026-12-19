import json,sys
HEAD='''<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Rekap SPMB mingguan</title>
<meta name="claude:search" content="Dashboard rekap mingguan penerimaan murid baru untuk 19 sekolah SD, SMP, SMA dan SMK. Menampilkan capaian Sudah Bayar terhadap target RKA per jenjang dan per sekolah dengan warna hijau, kuning dan merah, grafik tren mingguan, serta ringkasan WhatsApp siap salin. Admin mengunggah gambar laporan, AI membaca angkanya, lalu admin memeriksa sebelum menyimpan.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Libre+Caslon+Text:wght@400;700&display=swap">'''
t=open('template.html').read()
st=open(sys.argv[1]).read().strip().replace('<','\\u003c')
t=t.replace('__HEAD__',HEAD).replace('__HEADJS__',json.dumps(HEAD,ensure_ascii=False)).replace('__STATE__',st)
open(sys.argv[2],'w').write(t)
