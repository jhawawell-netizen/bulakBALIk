# bulakBALIk — Media & Public Issue Watch

Dasbor pengamatan publikasi media dan percakapan publik tentang Bali. Sumber dapat berupa media online, kanal berita/video, serta unggahan media sosial yang dapat diakses publik.

## Model pengamatan
- Pencatatan tidak menunggu verifikasi dari kepolisian, kejaksaan, pengadilan, atau instansi pemerintah.
- Setiap item adalah **jejak pemberitaan/konten**, bukan otomatis bukti bahwa peristiwa atau tuduhan di dalamnya benar.
- Label editorial membedakan belum diperiksa, tautan diperiksa, dan isi ditinjau. Label tersebut bukan pengesahan otoritas.
- Statistik utama mengukur jumlah item publikasi per 100.000 penduduk pada wilayah dan rentang waktu yang dipilih.
- Banyak artikel tentang satu peristiwa tetap dihitung sebagai beberapa item publikasi. Dashboard harus menyebutkan bahwa ini adalah intensitas pemberitaan, bukan jumlah perkara unik atau tingkat kriminalitas.
- Untuk arsip windu/dekade, rasio per kapita tidak dihitung sebelum tersedia denominator populasi pada tahun kejadian yang sebanding.
- Lokasi merujuk pada lokasi peristiwa sebagaimana disebut sumber, bukan otomatis asal atau domisili orang yang diberitakan.
- Tidak ada peringkat etnis/suku. Jangan menyimpulkan sifat kelompok penduduk dari jumlah pemberitaan.

## Denominator penduduk
Tabel `population_reference` berisi jumlah penduduk 2025 per kabupaten/kota, berdasarkan tabel BPS Provinsi Bali. Angka dibulatkan ke ribuan sesuai tampilan tabel sumber. Rasio terbaru memakai denominator 2025 sebagai pendekatan; tahun denominator ditampilkan di dashboard.

## Database
- `news_archive`: arsip pemberitaan/konten.
- `population_reference`: denominator penduduk per wilayah dan tahun.
- `cases`, `sources`, `assets`, `perpetrator_origins`: arsip perkara/aset terdahulu; bukan metrik utama konsep baru.

## Keamanan
- Row Level Security aktif; publik hanya dapat membaca.
- Jangan pernah memasukkan secret/service_role key ke HTML atau repository publik.
- Versi ini belum melakukan crawling otomatis. Konten perlu dimasukkan ke basis data; dashboard tidak mengarang data.

## Setup
Frontend GitHub Pages membaca data Supabase menggunakan Project URL dan publishable key. Jalankan `schema.sql` pada proyek baru, lalu isi konfigurasi di `index.html`.
