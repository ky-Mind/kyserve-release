<p align="center"><img src="gambar/sampul.png" alt="kyServe" width="100%"></p>

<p align="center">
<img alt="versi" src="https://img.shields.io/badge/versi-1.4-e8604c?style=for-the-badge">
<img alt="android" src="https://img.shields.io/badge/Android-8%2B-3fbf6f?style=for-the-badge&logo=android&logoColor=white">
<img alt="arsitektur" src="https://img.shields.io/badge/arm64-only-141412?style=for-the-badge">
</p>

<p align="center"><b><a href="https://github.com/ky-Mind/kyserve-release/releases/latest">⬇️ Unduh APK terbaru</a> · <a href="https://github.com/ky-Mind/kyserve-release/releases/tag/desktop-v1.0">💻 Versi desktop (uji coba)</a></b></p>

---

## ✨ Apa itu kyServe?

Satu aplikasi untuk menjalankan **beberapa server di HP atau komputer**. Tiap server ("app") punya domain, kunci tunnel, tombol Mulai/Berhenti, dan log sendiri.

| | |
|---|---|
| 📦 **Tambah app lewat JSON** | dari file, tempel langsung, atau link rilis GitHub |
| 🗂️ **Jenis server** | `statis` (menyajikan file Anda), `pengunduh` (unduh video, Android), `python` (menjalankan project Anda) |
| 🔁 **Nyala otomatis** | menyala lagi saat HP dihidupkan (Android) |
| 🖼️ **Ikon otomatis** | diambil dari ikon situs, bisa diganti |

### Android atau desktop?

| | 📱 Android 1.4 | 💻 Desktop 1.0 (uji coba) |
|---|---|---|
| `statis` | ✅ | ✅ |
| `pengunduh` | ✅ | ❌ |
| `python` | ✅ | ✅ |
| Nyala otomatis saat perangkat hidup | ✅ | ❌, jalankan kyServe sendiri |

## ✅ Bisa dan tidak bisa

**Bisa**
- Profil usaha, portofolio, katalog, blog, undangan, dokumentasi, dan game web sederhana.
- Data JSON untuk aplikasi Android, gambar, dan file unduhan (isi ZIP maksimal 300 MB).
- Aplikasi web yang bekerja di browser pengunjung, seperti kalkulator atau kuis.
- Dengan jenis `python`: API (misalnya memakai Flask), bot, formulir, login, atau database SQLite yang Anda tulis sendiri.

**Tidak bisa**
- Docker, PHP, WordPress, atau Node.js.
- Menggantikan VPS sepenuhnya: tidak ada akses root, dan server mati kalau perangkatnya mati.

### 🤖 Untuk project AI

| Jenis project | Cocok? |
|---|---|
| Memanggil AI cloud (Claude, OpenAI, Gemini) | ✅ ringan, pakai jenis `python`; lihat [caranya](#-cara-project-ai) |
| Model teks kecil di perangkat sendiri | ⚠️ lambat, butuh RAM besar, hanya untuk sedikit pengguna |
| Membuat gambar atau video, melatih model | ❌ di HP; butuh komputer dengan GPU |

Model AI hanyalah file angka. Untuk menjalankannya perlu program tersendiri dan RAM yang cukup untuk memuat hampir seluruh model.

## 📱 Tampilan (ilustrasi rancangan)

<p align="center"><img src="gambar/alur-layar.png" alt="Daftar app, tambah app, detail server" width="100%"></p>

## 🧭 Cara kerjanya

<p align="center"><img src="gambar/cara-kerja.png" alt="Alur dari aplikasi Anda ke kyServe" width="100%"></p>

## 🎒 Syarat

kyServe **tidak bisa dipakai tanpa tunnel**. Server di dalamnya hanya menerima koneksi dari perangkat itu sendiri; perangkat lain,
termasuk yang satu WiFi, mengaksesnya lewat Cloudflare Tunnel. Semuanya memakai akun dan domain **milik Anda sendiri**.

**Untuk semua pengguna**

| | Syarat | Keterangan |
|---|---|---|
| ☁️ | Akun Cloudflare | ada paket gratis |
| 🌐 | Domain sendiri | DNS-nya dikelola Cloudflare; domain biasanya berbayar |
| 💻 | Komputer dengan `cloudflared` | dipakai sekali untuk membuat tunnel |
| 🔑 | Satu tunnel per server | beserta file kuncinya (`.json`) |
| 📝 | Konfigurasi JSON | nama, jenis, domain, port |

**Perangkat yang menjadi server**

| | Syarat |
|---|---|
| 📱 Android | Android 8 ke atas, prosesor arm64, ruang kosong sekitar 500 MB, internet, sebaiknya terus dicas |
| 🖥️ Desktop | Windows, macOS, atau Linux 64-bit, dengan `cloudflared`; tambah Python 3.9 ke atas untuk jenis `python` |

**Menurut jenis server**

| Jenis | Yang disiapkan |
|---|---|
| `statis` | ZIP berisi `index.html` atau file lain |
| `python` | ZIP berisi `main.py`, dan `requirements.txt` kalau butuh pustaka |
| `pengunduh` | tidak perlu ZIP; hanya menyediakan **API**, jadi halaman webnya dibuat terpisah |

## 🚀 Cara memakai

### 1️⃣ Siapkan tunnel di Cloudflare

Tambahkan domain Anda ke Cloudflare, lalu pasang [`cloudflared`](https://github.com/cloudflare/cloudflared/releases) di komputer.
Jalankan sekali untuk tiap server:

```bash
cloudflared tunnel login
cloudflared tunnel create tokoku
cloudflared tunnel route dns tokoku data.contoh.id
```

1. `login` membuka browser untuk memilih domain Anda.
2. `create` membuat tunnel dan menampilkan lokasi file kuncinya, berupa file `.json` bernama ID tunnel.
   Itulah kunci yang diimpor ke kyServe.
3. `route dns` mengarahkan domain ke tunnel itu. Pakai domain yang sama dengan `domain` di JSON.

Token tunnel dari dashboard Cloudflare **tidak bisa dipakai**; kyServe membutuhkan file kunci `.json`.

### 2️⃣ Pasang kyServe

**📱 Android**
1. Unduh `kyServe-x.y.apk` dari [rilis terbaru](https://github.com/ky-Mind/kyserve-release/releases/latest) dan buka di HP.
2. Izinkan "instal aplikasi tidak dikenal" kalau diminta.

**🖥️ Desktop (uji coba)**
1. Unduh paket sesuai komputer Anda dari [rilis desktop](https://github.com/ky-Mind/kyserve-release/releases/tag/desktop-v1.0), lalu bongkar.
2. Jalankan `kyserve`. Pengaturannya terbuka di browser dan hanya bisa diakses dari komputer itu.
3. Biarkan jendelanya terbuka selama server dipakai.

Versi desktop baru diuji di Linux 64-bit. Paket Windows, macOS, dan Linux arm64 **belum diuji**. Paketnya belum ditandatangani,
jadi sistem bisa menampilkan peringatan.

### 3️⃣ Tambah dan nyalakan server

1. Pindahkan file kunci dan ZIP ke HP lewat kabel USB (untuk Android).
2. Tekan **+ Tambah App**, lalu isi konfigurasi JSON.
3. Impor kunci tunnel, lalu pilih ZIP untuk jenis `statis` atau `python`.
4. Tekan **Pasang**.
5. Untuk `python` yang butuh kunci API, isi menu **Kunci rahasia** (Android: di dalam **Konfigurasi**).
6. Tekan **Mulai** dan tunggu status **Tersambung**. Buka `https://domain-anda` untuk mencobanya.
7. Di Android, ketuk tulisan "Penghemat baterai masih aktif" untuk mematikannya.
8. Hapus salinan file kunci dari folder unduhan.

### 4️⃣ Mengganti isi server

Tekan **Berhenti**, ganti ZIP lewat **Konfigurasi** (Android) atau **Pengaturan** (desktop), lalu tekan **Mulai** lagi.
`jenis` tidak bisa diganti; hapus app itu lalu tambah lagi.

### 🔄 Pembaruan dari dalam aplikasi (mulai 1.3)

Saat ada versi baru, kyServe menampilkan pemberitahuan, lalu mengunduh dan memasangnya sendiri.
Pertama kali, Android meminta izin **Instal aplikasi tidak dikenal** untuk kyServe.
Tombol **Cek pembaruan** di layar utama bisa ditekan kapan saja; tidak perlu akun atau token.

## 📝 Isi JSON dan ZIP

### Konfigurasi JSON

```json
{
  "nama": "Data Tokoku",
  "jenis": "statis",
  "domain": "data.contoh.id",
  "port": 3200
}
```

| Kunci | Aturan |
|---|---|
| `nama` | 1 sampai 40 huruf |
| `jenis` | `statis`, `python`, atau `pengunduh` (Android) |
| `domain` | tanpa `https://` dan tanpa `/`, harus diarahkan ke tunnel app ini |
| `port` | 1024 sampai 65535, tidak boleh sama antar app |

Contoh siap salin ada di folder [`contoh/`](contoh):
[data-tokoku.json](contoh/data-tokoku.json) · [portofolio.json](contoh/portofolio.json) · [pengunduh.json](contoh/pengunduh.json) · [contoh-situs.zip](contoh/contoh-situs.zip) · [python.json](contoh/python.json) · [contoh-python.zip](contoh/contoh-python.zip)

### Isi ZIP untuk jenis `statis`

```
index.html      <- halaman utama
data.json       <- bisa diambil lewat https://domain-anda/data.json
gambar/...
```

### Isi ZIP untuk jenis `python`

```
main.py             <- wajib, dijalankan oleh kyServe
requirements.txt    <- opsional, pustaka dipasang otomatis
```

| Variabel | Isi |
|---|---|
| `HOST`, `PORT` | alamat yang harus dipakai server Anda |
| `DATA_DIR` | folder untuk menyimpan data; tidak hilang saat ZIP diganti |
| kunci Anda sendiri | diisi lewat menu **Kunci rahasia**, misalnya `OPENAI_API_KEY` |

- 🔑 Jangan menaruh kunci API atau `.env` di dalam ZIP. Pada jenis `statis`, semua isi ZIP bisa diunduh pengunjung.
- 🛑 Project berjalan dengan akses akun Anda dan bisa membaca data kyServe, termasuk kunci tunnel. Pasang hanya kode yang Anda percaya.
- 🔁 Kalau project berhenti, kyServe menyalakannya lagi setelah 5 detik.
- ⏳ Pustaka dipasang saat server pertama kali dinyalakan, jadi butuh internet dan waktu. Pemasangan diulang hanya kalau `requirements.txt` berubah.
- 📱 Di Android, Python-nya versi 3.12 bawaan aplikasi. `flask` dan `requests` sudah diuji. Pustaka yang butuh Rust atau kompiler C umumnya **gagal dipasang**.

### 🤖 Cara project AI

1. Tulis `main.py` yang menerima pertanyaan, memanggil API AI, lalu mengirim jawabannya.
2. Di Android, panggil API-nya lewat `requests`. SDK `openai` dan `anthropic` **tidak bisa dipasang** di sana. Di desktop, pustaka dipasang ke Python komputer Anda.
3. Simpan kunci API di menu **Kunci rahasia** dan baca dengan `os.environ["OPENAI_API_KEY"]`.
4. Beri login atau batas pemakaian. Tanpa itu, siapa pun yang tahu domainnya bisa menghabiskan kuota API Anda.

### Tambah lewat link rilis (Android)

Buat rilis GitHub berisi **satu** file `.json` dan, untuk `statis` atau `python`, **satu** file `.zip`. Tempel link halaman rilisnya di tab **Link rilis**. Repo private butuh *fine-grained token* dengan akses **Contents: Read-only**.

## 🔀 Laptop dan HP saling menggantikan

Satu tunnel boleh dijalankan di beberapa perangkat. Pasang app dengan domain, kunci tunnel, dan isi yang sama di keduanya.
Kalau salah satu mati, Cloudflare memakai yang lain. DNS tidak perlu diubah.

- **Bukan cadangan murni:** selama keduanya menyala, pengunjung bisa masuk ke yang mana saja.
- **Isi tidak disalin otomatis:** perbarui keduanya setiap ada perubahan. Untuk server yang menyimpan data, isinya akan berbeda.
- **Satu tunnel untuk satu app:** kyServe mengarahkan semua domain di tunnel itu ke satu server.
- **Yang terdeteksi hanya tunnel yang putus:** kalau programnya macet tetapi tunnelnya tersambung, sebagian pengunjung tetap mendapat error.

## 🛠️ Kalau ada masalah

Buka **Log** pada app itu, lalu cocokkan:

| Pesan atau gejala | Yang dilakukan |
|---|---|
| Itu bukan file kunci tunnel | pilih file `.json` hasil `cloudflared tunnel create`, bukan token atau konfigurasi |
| `Failed to get tunnel` | tunnelnya sudah dihapus atau kuncinya salah; buat tunnel baru dan ganti kuncinya |
| Terus "Menyambung…" | cek internet; untuk `python`, pastikan server memakai `HOST` dan `PORT` |
| Port dipakai aplikasi lain, atau tidak bisa dipakai | ganti `port` lewat **Edit** |
| main.py tidak ada di ZIP project | taruh `main.py` di bagian paling luar ZIP |
| Pustaka tidak bisa dipasang | hapus pustaka yang butuh Rust atau C dari `requirements.txt`, atau pakai versi desktop |
| cloudflared tidak ditemukan (desktop) | pasang `cloudflared`, atau taruh di folder yang sama dengan `kyserve` |
| Server mati sendiri di HP | matikan penghemat baterai untuk kyServe |

## ⚠️ Perlu diketahui

- 🔐 Kunci tunnel adalah **rahasia**: jangan taruh di rilis, chat, atau tangkapan layar. Pindahkan lewat kabel USB.
- 📶 Belum ada mode WiFi lokal: tanpa kunci tunnel, server tidak bisa dipasang atau dinyalakan.
- 🧩 Login, database, dan kiriman data hanya bisa lewat jenis `python`, dengan kode Anda sendiri.
- 🌐 Server `statis` hanya melayani permintaan GET/HEAD dan tidak mengirim header CORS. Aplikasi Android bisa mengambil datanya; halaman web dari domain lain tidak.
- 🔋 HP mati = server mati. Sebagian merek HP agresif mematikan aplikasi di latar belakang.

## 📄 Lisensi

Hak cipta © 2026 ky-Mind. kyServe adalah perangkat lunak bebas di bawah **GNU General Public License v3.0**,
lihat [LICENSE](LICENSE). Anda boleh memakai, mengubah, dan menyebarkannya; kalau menyebarkan versi ubahan,
lisensinya tetap GPL-3.0 dan kode sumbernya ikut disertakan.

**Kode sumber:** tiap [rilis](https://github.com/ky-Mind/kyserve-release/releases) menyertakan `kyServe-x.y-source.zip`
untuk versi APK yang sama, dan rilis desktop menyertakan `kyServe-desktop-x.y-source.zip`.
Komponen pihak ketiga dan lisensinya ada di [PIHAK-KETIGA.md](PIHAK-KETIGA.md).

Aplikasi diberikan apa adanya tanpa jaminan. Pengguna bertanggung jawab atas server dan konten yang dijalankan,
termasuk mematuhi hak cipta dan ketentuan platform.
