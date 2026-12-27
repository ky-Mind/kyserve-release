<p align="center"><img src="gambar/sampul.png" alt="kyServe" width="100%"></p>

<p align="center">
<img alt="versi" src="https://img.shields.io/badge/versi-1.3-e8604c?style=for-the-badge">
<img alt="android" src="https://img.shields.io/badge/Android-8%2B-3fbf6f?style=for-the-badge&logo=android&logoColor=white">
<img alt="arsitektur" src="https://img.shields.io/badge/arm64-only-141412?style=for-the-badge">
</p>

<p align="center"><b><a href="https://github.com/ky-Mind/kyserve-release/releases/latest">⬇️ Unduh APK terbaru</a></b></p>

---

## ✨ Apa itu kyServe?

Satu aplikasi untuk menjalankan **beberapa server di HP**. Tiap server ("app") punya domain, kunci tunnel, tombol Mulai/Berhenti, dan log sendiri.

| | |
|---|---|
| 📦 **Tambah app lewat JSON** | dari file, tempel langsung, atau link rilis GitHub |
| 🗂️ **Dua jenis server** | `statis` (menyajikan file Anda) dan `pengunduh` (unduh video) |
| 🔁 **Nyala otomatis** | menyala lagi saat HP dihidupkan |
| 🖼️ **Ikon otomatis** | diambil dari ikon situs, bisa diganti |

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
| `jenis` | `statis` atau `pengunduh` |
| `domain` | tanpa `https://` dan tanpa `/`, harus diarahkan ke tunnel app ini |
| `port` | 1024 sampai 65535, tidak boleh sama antar app |

Contoh siap salin ada di folder [`contoh/`](contoh):
[data-tokoku.json](contoh/data-tokoku.json) · [portofolio.json](contoh/portofolio.json) · [pengunduh.json](contoh/pengunduh.json) · [contoh-situs.zip](contoh/contoh-situs.zip)

### Isi ZIP untuk jenis `statis`

```
index.html      <- halaman utama
data.json       <- bisa diambil lewat https://domain-anda/data.json
gambar/...
```

### Tambah lewat link rilis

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

## ⚠️ Perlu diketahui

- 🔐 Kunci tunnel adalah **rahasia**: jangan taruh di rilis, chat, atau tangkapan layar. Pindahkan lewat kabel USB.
- 📶 Belum ada mode WiFi lokal: tanpa kunci tunnel, server tidak bisa dipasang atau dinyalakan.
- 🧩 Server dengan login, database, atau menerima kiriman data **belum didukung**.
- 🌐 Server `statis` hanya melayani permintaan GET/HEAD dan tidak mengirim header CORS. Aplikasi Android bisa mengambil datanya; halaman web dari domain lain tidak.
- 🔋 HP mati = server mati. Sebagian merek HP agresif mematikan aplikasi di latar belakang.

## 📄 Lisensi

Hak cipta © 2026 ky-Mind. kyServe adalah perangkat lunak bebas di bawah **GNU General Public License v3.0**,
lihat [LICENSE](LICENSE). Anda boleh memakai, mengubah, dan menyebarkannya; kalau menyebarkan versi ubahan,
lisensinya tetap GPL-3.0 dan kode sumbernya ikut disertakan.

**Kode sumber:** tiap [rilis](https://github.com/ky-Mind/kyserve-release/releases) menyertakan `kyServe-x.y-source.zip`
untuk versi APK yang sama.
Komponen pihak ketiga dan lisensinya ada di [PIHAK-KETIGA.md](PIHAK-KETIGA.md).

Aplikasi diberikan apa adanya tanpa jaminan. Pengguna bertanggung jawab atas server dan konten yang dijalankan,
termasuk mematuhi hak cipta dan ketentuan platform.
