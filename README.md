# bulakBALIk — Bali Crime & Asset Watch

Dashboard GitHub Pages yang membaca statistik langsung dari Supabase.

## Setup database
1. Buat proyek Supabase.
2. Buka SQL Editor dan jalankan seluruh isi `schema.sql`.
3. Dari Project Settings → API Keys, salin Project URL dan **publishable key**.
4. Masukkan keduanya ke konstanta `SUPABASE_URL` dan `SUPABASE_PUBLISHABLE_KEY` di `index.html`, lalu commit.
5. Masukkan kasus, sumber, dan temuan aset melalui Supabase Table Editor menggunakan akun admin.

## Fungsi dashboard
- Menghitung kasus terverifikasi dan dalam penelusuran dari tabel `cases`.
- Menghitung jumlah sumber dari tabel `sources`; beberapa artikel untuk satu perkara tidak menggandakan jumlah kasus.
- Filter kata kunci, kabupaten/kota, dan kategori.
- Statistik kategori dan daftar temuan aset.

## Keamanan dan batasan
- Row Level Security aktif; publik hanya dapat membaca.
- Tidak ada kebijakan insert/update/delete untuk anon/authenticated.
- Jangan pernah memasukkan secret/service_role key ke HTML atau repository publik.
- Versi ini **belum melakukan crawling berita otomatis**. Data perlu dimasukkan dan diverifikasi oleh admin. Dashboard tidak membuat angka atau tuduhan otomatis.
- Statistik per kapita memerlukan denominator penduduk resmi dengan tahun/sumber yang jelas; belum dihitung oleh skema awal.
- Publikasikan berdasarkan wilayah dan jenis perkara, bukan etnis/suku. Bedakan dugaan dari putusan.
