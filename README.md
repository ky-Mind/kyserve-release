<p align="center"><img src="gambar/sampul.png" alt="kyServe" width="100%"></p>

<p align="center">
<img alt="versi" src="https://img.shields.io/badge/versi-1.3-e8604c?style=for-the-badge">
<img alt="android" src="https://img.shields.io/badge/Android-8%2B-3fbf6f?style=for-the-badge&logo=android&logoColor=white">
<img alt="arsitektur" src="https://img.shields.io/badge/arm64-only-141412?style=for-the-badge">
</p>

<p align="center"><b><a href="https://github.com/ky-Mind/kyserve-release/releases/latest">⬇️ Unduh APK terbaru</a> · <a href="https://github.com/ky-Mind/kyserve-release/releases/tag/desktop-v1.0">💻 Versi desktop (uji coba)</a></b></p>

---

## ✨ Apa itu kyServe?

Satu aplikasi untuk menjalankan **beberapa server di HP**. Tiap server ("app") punya domain, kunci tunnel, tombol Mulai/Berhenti, dan log sendiri.

| | |
|---|---|
| 📦 **Tambah app lewat JSON** | dari file, tempel langsung, atau link rilis GitHub |
| 🗂️ **Jenis server** | `statis` (menyajikan file Anda), `pengunduh` (unduh video, Android), `python` (menjalankan project Anda, desktop) |
| 🔁 **Nyala otomatis** | menyala lagi saat HP dihidupkan |
| 🖼️ **Ikon otomatis** | diambil dari ikon situs, bisa diganti |

### Android atau desktop?

| | 📱 Android 1.3 | 💻 Desktop 1.0 (uji coba) |
|---|---|---|
| `statis` | ✅ | ✅ |
| `pengunduh` | ✅ | ❌ |
| `python` | menyusul di 1.4 | ✅ |
| Nyala otomatis saat perangkat hidup | ✅ | ❌, jalankan kyServe sendiri |

## ✅ Bisa dan tidak bisa

**Bisa**
- Profil usaha, portofolio, katalog, blog, undangan, dokumentasi, dan game web sederhana.
- Data JSON untuk aplikasi Android, gambar, dan file unduhan (isi ZIP maksimal 300 MB).
- Aplikasi web yang bekerja di browser pengunjung, seperti kalkulator atau kuis.
- Dengan jenis `python`: API, bot, formulir, login, atau database SQLite yang Anda tulis sendiri.

**Tidak bisa**
- Docker, PHP, WordPress, atau Node.js.
- Menggantikan VPS sepenuhnya: tidak ada akses root, dan server mati kalau perangkatnya mati.

### 🤖 Untuk project AI

| Jenis project | Cocok? |
|---|---|
| Memanggil AI cloud (Claude, OpenAI, Gemini) | ✅ ringan, pakai jenis `python` |
| Model teks kecil di perangkat sendiri | ⚠️ lambat, butuh RAM besar, hanya untuk sedikit pengguna |
| Membuat gambar atau video, melatih model | ❌ di HP; butuh komputer dengan GPU |

Model AI hanyalah file angka. Untuk menjalankannya perlu program tersendiri dan RAM yang cukup untuk memuat hampir seluruh model.

## 📱 Tampilan (ilustrasi rancangan)

<p align="center"><img src="gambar/alur-layar.png" alt="Daftar app, tambah app, detail server" width="100%"></p>

## 🧭 Cara kerjanya

<p align="center"><img src="gambar/cara-kerja.png" alt="Alur dari aplikasi Anda ke kyServe" width="100%"></p>

## 🎒 Yang Anda butuhkan

kyServe **tidak bisa dipakai tanpa tunnel**. Server di dalamnya hanya menerima koneksi dari HP itu sendiri; perangkat lain,
termasuk yang satu WiFi, mengaksesnya lewat Cloudflare Tunnel. Semuanya memakai akun dan domain **milik Anda sendiri**.

| | Kebutuhan | Keterangan |
|---|---|---|
| 📱 | HP Android 8 ke atas, prosesor arm64 | sebaiknya terus dicas dan tersambung internet |
| ☁️ | Akun Cloudflare | ada paket gratis |
| 🌐 | Domain sendiri | DNS-nya dikelola Cloudflare; domain biasanya berbayar |
| 🔑 | Satu tunnel per server | beserta file kunci `credentials.json` |
| 📝 | Konfigurasi JSON | nama, jenis, domain, port |
| 🗜️ | ZIP isi situs | hanya untuk jenis `statis` |

Jenis `pengunduh` tidak butuh ZIP, tetapi hanya menyediakan **API**. Halaman webnya dibuat terpisah.

## 🚀 Pasang

1. Unduh `kyServe-x.y.apk` dari halaman **Releases**, buka di HP, izinkan "instal aplikasi tidak dikenal".
2. Buka kyServe, tekan **+ Tambah App**.
3. Isi JSON, impor kunci tunnel, pilih ZIP (khusus `statis`), lalu **Pasang** dan **Mulai**.
4. Matikan penghemat baterai untuk kyServe.

### 💻 Pasang di komputer

1. Pasang [`cloudflared`](https://github.com/cloudflare/cloudflared/releases). Untuk jenis `python`, pasang juga Python 3.9 ke atas.
2. Unduh paket sesuai komputer Anda dari [rilis desktop](https://github.com/ky-Mind/kyserve-release/releases/tag/desktop-v1.0), lalu bongkar.
3. Jalankan `kyserve`. Pengaturannya terbuka di browser, hanya bisa diakses dari komputer itu.
4. Biarkan jendelanya terbuka selama server dipakai.

Versi desktop baru diuji di Linux. Paket Windows dan macOS **belum diuji** dan belum ditandatangani, jadi sistem bisa menampilkan peringatan.

### 🔄 Pembaruan dari dalam aplikasi (mulai 1.3)

Saat ada versi baru, kyServe menampilkan pemberitahuan, lalu mengunduh dan memasangnya sendiri.
Pertama kali, Android meminta izin **Instal aplikasi tidak dikenal** untuk kyServe.
Tombol **Cek pembaruan** di layar utama bisa ditekan kapan saja; tidak perlu akun atau token.

## 📝 Buat JSON Anda sendiri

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
| `jenis` | `statis`, `python` (desktop), atau `pengunduh` (Android) |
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

### Tambah lewat link rilis (Android)

Buat rilis GitHub berisi **satu** file `.json` dan, untuk `statis`, **satu** file `.zip`. Tempel link halaman rilisnya di tab **Link rilis**. Repo private butuh *fine-grained token* dengan akses **Contents: Read-only**.

## ☁️ Yang disiapkan di Cloudflare

Aplikasi tidak membuat tunnel atau DNS. Siapkan sekali untuk tiap server, dari komputer yang sudah terpasang
[`cloudflared`](https://github.com/cloudflare/cloudflared/releases):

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

## 🔀 Laptop dan HP saling menggantikan

Satu tunnel boleh dijalankan di beberapa perangkat. Pasang app dengan domain, kunci tunnel, dan isi yang sama di keduanya.
Kalau salah satu mati, Cloudflare memakai yang lain. DNS tidak perlu diubah.

- **Bukan cadangan murni:** selama keduanya menyala, pengunjung bisa masuk ke yang mana saja.
- **Isi tidak disalin otomatis:** perbarui keduanya setiap ada perubahan. Untuk server yang menyimpan data, isinya akan berbeda.
- **Satu tunnel untuk satu app:** kyServe mengarahkan semua domain di tunnel itu ke satu server.
- **Yang terdeteksi hanya tunnel yang putus:** kalau programnya macet tetapi tunnelnya tersambung, sebagian pengunjung tetap mendapat error.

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
