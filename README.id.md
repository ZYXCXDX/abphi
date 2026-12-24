# ░A░B░Phi░ “𝛂βφ”

[![Peta Repositori](https://img.shields.io/badge/Peta_Repositori-Buka_Peta_Interaktif-2563eb?style=for-the-badge&logo=github)](https://htmlpreview.github.io/?https://raw.githubusercontent.com/ZYXCXDX/abphi/main/docs/RepoMap.html) ![Bahasa](https://img.shields.io/badge/Bahasa--555?style=for-the-badge&logo=googletranslate&logoColor=white) [![🇬🇧](https://img.shields.io/badge/-%F0%9F%87%AC%F0%9F%87%A7-f8f8ff?style=for-the-badge)](README.md)

**Basis pengetahuan modular universal dan kerangka kerja alur kerja agen untuk membangun, menjalankan, dan meningkatkan pekerjaan berbantuan AI.**

ABPHI menyatukan pengetahuan praktis, keterampilan yang dapat digunakan kembali, referensi keputusan teknis, peran agen, alur kerja eksekusi, kontrol kualitas, serta panduan integrasi dalam satu repositori yang mudah dinavigasi. ABPHI dirancang agar dapat digunakan oleh satu agen yang mumpuni, sub-agen native, eksekusi hibrida, maupun runner headless eksternal.

Repositori ini pada dasarnya merupakan kerangka kerja dan sistem pengetahuan. Kemampuan runtime seperti penjadwalan, eksekusi persisten, telemetri provider, dan layanan MCP dispesifikasikan secara terpisah dari instruksi yang dapat dibaca agen. Dokumentasi alur kerja tidak boleh menyiratkan bahwa suatu fitur runtime sudah tersedia apabila fitur tersebut belum diimplementasikan.

## Prinsip desain

- **Satu model orkestrasi, beberapa topologi eksekusi.** Peran menjelaskan tanggung jawab; adapter menentukan apakah pekerjaan dilakukan oleh satu agen, beberapa agen, atau tool deterministik.
- **Single-agent adalah baseline kelas utama.** Tidak ada alur kerja yang boleh mensyaratkan dukungan sub-agen agar tetap dapat digunakan.
- **State tetap tersedia lintas sesi.** State proyek yang perlu dipertahankan harus disimpan dalam berkas dan penyimpanan terstruktur, bukan hanya dalam riwayat percakapan.
- **Ukur hal yang memang dapat diukur.** Penggunaan yang dilaporkan provider, sinyal rate-limit provider, estimasi lokal, dan penghematan dari pemangkasan output tool harus tetap dibedakan.
- **Utamakan pekerjaan deterministik sebelum pekerjaan generatif.** Pilih skrip, pengujian, parser, CLI, dan tool lain yang hasilnya dapat diverifikasi apabila semuanya dapat menjalankan tugas secara andal.
- **Perubahan kecil yang tuntas.** Minimalkan kode, dependensi, konteks, dan output yang tidak diperlukan tanpa mengorbankan kebenaran, keamanan, aksesibilitas, maupun pengujian.
- **Integrasi selektif.** Proyek eksternal dirujuk dan dihubungkan melalui adapter yang eksplisit; kode, skill, merek dagang, dan lisensinya tidak disalin secara diam-diam.
- **Bukti dan asal-usul informasi.** Dokumentasikan sumber, tanggal verifikasi, asumsi, keterbatasan, dan tingkat keyakinan untuk klaim yang dapat berubah.
- **Modular berdasarkan domain dan tugas.** Arahkan pekerjaan ke kumpulan pengetahuan dan skill relevan yang paling kecil, alih-alih memuat seluruh repositori.

## Alur kerja universal

ABPHI menggunakan satu siklus eksekusi yang dapat digunakan kembali:

`SENSE → PLAN → ROUTE → SCHEDULE → EXECUTE → VERIFY → CHECKPOINT`

Layanan lintas fungsi—kebijakan, manajemen konteks, penyimpanan state, cache, telemetri, dan tata kelola—mendukung setiap fase. Rencana tugas direpresentasikan sebagai graf yang memperhitungkan dependensi; topologi eksekusi dipilih berdasarkan kemampuan platform dan batasan pengguna yang benar-benar tersedia.

## Peta repositori

| Path | Tujuan |
|---|---|
| `START-HERE.md` | Titik awal bagi manusia dan agen |
| `docs/` | Arsitektur, konvensi, taksonomi, routing, dan peta yang dihasilkan |
| `_meta/` | Manifest yang dapat dibaca mesin, skema, glosarium, dan logika seleksi |
| `_templates/` | Template kanonis dan spesifikasi metadata |
| `Shared/` | Pola prompt, kontrak, QA, dan keselamatan lintas domain |
| `Text/`, `Coding/`, `Data/`, `Reasoning/` | Pengetahuan praktis dan skill khusus tugas |
| `Agents/` | Peran, orkestrasi, memori, state, telemetri, dan integrasi |
| `Documents/`, `Diagrams/`, `Image/`, `Audio/`, `Video/` | Alur kerja dokumen dan multimodal |
| `Alt-Refs/` | Referensi proyek eksternal yang dikurasi; bukan salinan vendored |
| `vendor/` | Hanya dependensi source pihak ketiga yang secara eksplisit disetujui |
| `scripts/`, `tests/` | Validasi repositori, pembuatan artefak, dan pemeriksaan otomatis |

Lihat [START-HERE.md](START-HERE.md) untuk jalur membaca yang disarankan dan [docs/RepoMap.html](docs/RepoMap.html) untuk peta repositori yang dapat dinavigasi.

## Cara menggunakan

1. Mulai dari [START-HERE.md](START-HERE.md).
2. Identifikasi domain tugas, lalu baca `README.md` dan `SELECTION-RULES.md` yang berlaku di domain tersebut.
3. Muat hanya skill, referensi, kontrak output, dan quality gate yang relevan.
4. Patuhi batasan eksplisit proyek serta keputusan stack yang sudah ada.
5. Untuk pekerjaan multi-langkah, buat atau perbarui rencana tugas dan simpan state yang perlu dipertahankan apabila lingkungan mendukung akses berkas.
6. Verifikasi hasil kerja berdasarkan kriteria penerimaannya; laporkan keterbatasan secara jujur.

## Status repositori

Struktur awal dan spesifikasi fondasional sedang dibangun. Dokumen yang menjelaskan suatu kemampuan yang direncanakan bukanlah bukti bahwa runtime yang dapat dieksekusi, konektor provider, installer, atau adapter platform terkait sudah diimplementasikan maupun diuji. Lihat [docs/STATUS.md](docs/STATUS.md) untuk mengetahui batas antara implementasi dan verifikasi.

## Referensi eksternal dan atribusi

Proyek eksternal dicantumkan di [Alt-Refs](Alt-Refs/README.md). ABPHI tidak mengklaim kepemilikan atas kode, skill, nama, maupun merek mereka. Setiap integrasi harus diperiksa terhadap repositori upstream, lisensi, model keamanan, versi platform yang didukung, serta instruksi instalasi terkini sebelum digunakan.

## Lisensi

Materi orisinal ABPHI ditawarkan berdasarkan **Apache License 2.0 ATAU MIT License**, sesuai pilihan pengguna. Lihat [LICENSE](LICENSE), [LICENSE-APACHE](LICENSE-APACHE), dan [LICENSE-MIT](LICENSE-MIT). Materi pihak ketiga tetap tunduk pada lisensi dan pemberitahuan masing-masing.
