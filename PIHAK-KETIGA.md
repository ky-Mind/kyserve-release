# Komponen pihak ketiga di dalam APK

| Komponen | Kegunaan | Lisensi | Sumber |
|---|---|---|---|
| youtubedl-android 0.18.1 | menjalankan yt-dlp dan ffmpeg di Android | GPL-3.0 | https://github.com/yausername/youtubedl-android |
| yt-dlp | mengambil media | Unlicense | https://github.com/yt-dlp/yt-dlp |
| FFmpeg | menggabung dan mengubah media | LGPL/GPL (tergantung build) | https://ffmpeg.org |
| Python | menjalankan yt-dlp dan project Python | PSF License | https://www.python.org |
| pip 25.0.1 (mulai 1.4) | memasang pustaka project Python | MIT | https://github.com/pypa/pip |
| cloudflared | tunnel Cloudflare | Apache-2.0 | https://github.com/cloudflare/cloudflared |
| NanoHTTPD 2.3.1 | server HTTP | BSD-3-Clause | https://github.com/NanoHttpd/nanohttpd |

Versi desktop tidak menyertakan komponen di atas. Isinya hanya kode kyServe dan pustaka standar Go
(BSD-3-Clause, https://go.dev). `cloudflared` dan Python dipasang sendiri oleh pengguna.

cloudflared di APK dibangun ulang untuk Android dengan satu tambahan kecil (resolver DNS memakai DNS milik HP).

Hak cipta masing-masing komponen tetap milik pembuatnya. Merek YouTube, Instagram, Facebook, Threads,
TikTok, X, dan Cloudflare milik pemiliknya; kyServe tidak berafiliasi dengan mereka.

## Kode sumber

- Kode kyServe per versi: berkas `kyServe-x.y-source.zip` di halaman rilis. Tambahan untuk cloudflared ada di
  `android/cloudflared-patch/` di dalam arsip itu.
- Kode komponen lain: di tautan "Sumber" pada tabel di atas. Biner Python dan FFmpeg berasal dari paket
  youtubedl-android 0.18.1.
