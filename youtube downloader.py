from pathlib import Path
import yt_dlp

# Dosyaları doğrudan Masaüstü -> indirilenler klasörüne kaydeder
MASAUSTU_KLASOR = Path.home() / "Desktop" / "indirilenler"


def ara(arama_metni: str, tur: str = "video") -> list[dict]:
  opts = {
      "quiet": True,
      "no_warnings": True,
      "extract_flat": True,
  }
  with yt_dlp.YoutubeDL(opts) as ydl:
    if tur == "liste":
      # YouTube üzerinde oynatma listesi araması yapar
      arama_url = f"https://www.youtube.com/results?search_query={arama_metni}&sp=EgIQAw%253D%253D"
      bilgi = ydl.extract_info(arama_url, download=False)
    else:
      # Normal video araması yapar
      bilgi = ydl.extract_info(f"ytsearch10:{arama_metni}", download=False)

    return bilgi.get("entries", [])[:10]


def indir(
    kayitlar: list[dict], mod: str = "video", klasor: Path = MASAUSTU_KLASOR
) -> None:
  klasor.mkdir(parents=True, exist_ok=True)

  ayarlar = {
      "outtmpl": str(klasor / "%(title)s.%(ext)s"),
      "noplaylist": False,  # Liste seçilirse içindeki tüm videoları indirir
      "ignoreerrors": True,
  }

  if mod == "mp3":
    ayarlar.update({
        "format": "bestaudio/best",
        "postprocessors": [{
            "key": "FFmpegExtractAudio",
            "preferredcodec": "mp3",
            "preferredquality": "192",
        }],
    })
  else:
    ayarlar.update({
        "format": "bestvideo+bestaudio/best",
        "merge_output_format": "mp4",
    })

  with yt_dlp.YoutubeDL(ayarlar) as ydl:
    for kayit in kayitlar:
      url = kayit.get("url")
      if not url and kayit.get("id"):
        if kayit.get("_type") == "playlist":
          url = f"https://www.youtube.com/playlist?list={kayit['id']}"
        else:
          url = f"https://www.youtube.com/watch?v={kayit['id']}"

      if url:
        print(f"\nİndiriliyor: {kayit.get('title', url)}")
        ydl.download([url])


if __name__ == "__main__":
  sorgu = input("Aranacak kelime/konu: ").strip()
  tur_secim = input("Liste mi yoksa video mu? (liste / video): ").strip().lower()
  tur = "liste" if tur_secim == "liste" else "video"

  print("\nAranıyor...")
  sonuclar = ara(sorgu, tur)

  if not sonuclar:
    print("Sonuç bulunamadı.")
    raise SystemExit

  print(f"\n--- En İyi Uyuşan İlk 10 {tur.capitalize()} ---")
  for i, item in enumerate(sonuclar, start=1):
    baslik = item.get("title", "Başlıksız")
    kanal = item.get("uploader") or item.get("channel") or "Bilinmeyen Kanal"
    print(f"{i}. {baslik} ({kanal})")

  secim = (
      input("\nHepsini indir: 'e' | Numara seç (örn: 1,3,5): ")
      .strip()
      .lower()
  )
  mod = input("Format (video / mp3) [varsayılan: video]: ").strip().lower()
  secilen_mod = mod if mod in ("video", "mp3") else "video"

  if secim == "e":
    indir(sonuclar, secilen_mod)
  else:
    indeksler = []
    for parca in secim.split(","):
      parca = parca.strip()
      if parca.isdigit():
        idx = int(parca) - 1
        if 0 <= idx < len(sonuclar):
          indeksler.append(idx)
    if indeksler:
      indir([sonuclar[i] for i in indeksler], secilen_mod)
    else:
      print("Geçerli seçim yapılmadı.")
      raise SystemExit

  print(f"\nTamamlandı! Dosyalar buraya kaydedildi: {MASAUSTU_KLASOR}")