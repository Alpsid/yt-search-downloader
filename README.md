# 🎬 YT Search Downloader

[🇬🇧 English](#english) | [🇹🇷 Türkçe](#türkçe)

---

<a name="english"></a>
## 🇬🇧 English

A lightweight Python CLI tool powered by `yt-dlp` that lets you search YouTube videos or playlists directly from the terminal and download them in **MP4 (video)** or **MP3 (audio)** format.

### ✨ Features
- **Direct YouTube Search:** Search for videos or playlists by keyword without needing to copy URLs manually.
- **Top 10 Results:** Displays the best 10 matching videos or playlists along with their channel names.
- **Flexible Selection:** Download all results at once (`e`) or pick specific ones by number (e.g. `1,3,5`).
- **Format Choice:** Save as high-quality **MP4** (`bestvideo+bestaudio`) or extract **192 kbps MP3** audio.
- **Playlist Support:** Automatically downloads all videos inside a selected playlist.
- **Auto-Save Folder:** Automatically creates and saves files to `Desktop/indirilenler`.
- **Executable Option:** Includes a standalone Windows executable (`Youtube Downloader.exe`) for running without Python installed.

### 📋 Requirements
- **Python 3.10+** (if running from source)
- **`yt-dlp`**
- **FFmpeg** (required for merging video/audio into `.mp4` and converting audio to `.mp3`)

### 🚀 Installation & Usage

#### Option 1: Run from Python Source
1. Clone the repository:
   ```bash
   git clone https://github.com/<your-username>/yt-search-downloader.git
   cd yt-search-downloader
   ```
2. Install dependencies:
   ```bash
   pip install yt-dlp
   ```
3. Ensure **FFmpeg** is installed and available in your system `PATH`.
4. Run the script:
   ```bash
   python "youtube downloader.py"
   ```

#### Option 2: Run the Windows Executable
- Download and run `Youtube Downloader.exe` directly (make sure FFmpeg is available in your `PATH` for MP4 merging and MP3 extraction).

### 💻 Example Workflow
```text
Aranacak kelime/konu: lofi hip hop
Liste mi yoksa video mu? (liste / video): video

--- En İyi Uyuşan İlk 10 Video ---
1. Lofi Hip Hop Radio ... (Lofi Girl)
2. ...

Hepsini indir: 'e' | Numara seç (örn: 1,3,5): 1,2
Format (video / mp3) [varsayılan: video]: mp3
```
Downloaded files will be saved to: `~/Desktop/indirilenler`

---

<a name="türkçe"></a>
## 🇹🇷 Türkçe

`yt-dlp` altyapısını kullanan; terminal üzerinden doğrudan YouTube videosu veya oynatma listesi arayıp **MP4 (video)** ya da **MP3 (ses)** olarak indirmenizi sağlayan hafif bir Python komut satırı (CLI) aracıdır.

### ✨ Özellikler
- **Doğrudan YouTube Araması:** Link kopyalamaya gerek kalmadan anahtar kelime ile video veya oynatma listesi arar.
- **İlk 10 Sonuç:** En iyi eşleşen ilk 10 sonucu başlık ve kanal adıyla listeler.
- **Esnek Seçim:** Sonuçların tamamını (`e`) veya seçtiğiniz numaraları (ör. `1,3,5`) indirebilirsiniz.
- **Format Seçeneği:** En yüksek kalitede **MP4** video veya **192 kbps MP3** ses dosyası olarak kaydeder.
- **Oynatma Listesi Desteği:** Liste seçildiğinde listedeki tüm videoları otomatik olarak indirir.
- **Otomatik Kayıt Klasörü:** Dosyaları otomatik olarak `Masaüstü/indirilenler` klasörüne kaydeder.
- **EXE Desteği:** Python kurulu olmayan Windows bilgisayarlarda doğrudan çalıştırılabilen `Youtube Downloader.exe` dosyasına uyumludur.

### 📋 Gereksinimler
- **Python 3.10+** (kaynak koddan çalıştırmak için)
- **`yt-dlp`**
- **FFmpeg** (`.mp4` birleştirme ve `.mp3` dönüştürme işlemleri için gereklidir)

### 🚀 Kurulum ve Kullanım

#### Yöntem 1: Python Kaynak Kodundan Çalıştırma
1. Repoyu klonlayın:
   ```bash
   git clone https://github.com/<kullanici-adin>/yt-search-downloader.git
   cd yt-search-downloader
   ```
2. Gerekli kütüphaneyi yükleyin:
   ```bash
   pip install yt-dlp
   ```
3. **FFmpeg**'in sisteminizde kurulu ve `PATH` değişkenine ekli olduğundan emin olun.
4. Uygulamayı başlatın:
   ```bash
   python "youtube downloader.py"
   ```

#### Yöntem 2: Windows Uygulaması (.exe) ile Çalıştırma
- `Youtube Downloader.exe` dosyasını doğrudan çalıştırabilirsiniz (MP4 birleştirme ve MP3 dönüştürme için sisteminizde FFmpeg bulunmalıdır).

### 💻 Örnek Kullanım
```text
Aranacak kelime/konu: python dersleri
Liste mi yoksa video mu? (liste / video): liste

--- En İyi Uyuşan İlk 10 Liste ---
1. Sıfırdan Python Kursu (Örnek Kanal)
2. ...

Hepsini indir: 'e' | Numara seç (örn: 1,3,5): 1
Format (video / mp3) [varsayılan: video]: video
```
İndirilen tüm dosyalar otomatik olarak şu klasöre kaydedilir: `Masaüstü/indirilenler`

---

## 📄 License / Lisans
MIT License
