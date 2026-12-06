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

### 📋 Requirements
- **Python 3.10+**
- **`yt-dlp`**
- **FFmpeg** (required for merging video/audio into `.mp4` and converting audio to `.mp3`)

### 🚀 Installation & Usage

> ⚠️ **Important Note:** If `Youtube Downloader.exe` is present in the folder, **do not open it directly**—it is the `yt-dlp` binary itself and will not launch the application. You only need to download and run the main `.py` file (`youtube downloader.py`).

1. Download the main Python file (`youtube downloader.py`) directly from this repository, or clone the repo:
   ```bash
   git clone https://github.com/Alpsid/yt-search-downloader.git
   cd yt-search-downloader
   ```
2. Install `yt-dlp`:
   ```bash
   pip install yt-dlp
   ```
3. Make sure **FFmpeg** is installed and added to your system `PATH`.
4. Run the `.py` file:
   ```bash
   python "youtube downloader.py"
   ```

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

### 📋 Gereksinimler
- **Python 3.10+**
- **`yt-dlp`**
- **FFmpeg** (`.mp4` birleştirme ve `.mp3` dönüştürme işlemleri için gereklidir)

### 🚀 Kurulum ve Kullanım

> ⚠️ **Önemli Not:** Klasörde yer alan `Youtube Downloader.exe` dosyası aslında `yt-dlp` aracının kendisidir ve doğrudan açıldığında program çalışmaz. Kullanmak için **yalnızca ana `.py` dosyasını (`youtube downloader.py`)** indirip çalıştırmanız yeterlidir.

1. Repodan yalnızca ana Python dosyasını (`youtube downloader.py`) indirin veya repoyu klonlayın:
   ```bash
   git clone https://github.com/Alpsid/yt-search-downloader.git
   cd yt-search-downloader
   ```
2. `yt-dlp` kütüphanesini yükleyin:
   ```bash
   pip install yt-dlp
   ```
3. **FFmpeg**'in sisteminizde kurulu ve `PATH` değişkenine ekli olduğundan emin olun.
4. `.py` uzantılı dosyayı çalıştırın:
   ```bash
   python "youtube downloader.py"
   ```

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
