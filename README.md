# Dosya Düzenleyici

Linux için sade bir dosya dönüştürücü. Video, ses, resim, döküman ve arşiv dosyalarını birkaç tıkla dönüştür.

## Ne yapar?

- **Video** — telefonda açılmayan dosyaları düzelt, çözünürlük düşür, mp3 çıkar, gif yap
- **Ses** — mp3, opus, flac, wav, m4a arası dönüşüm
- **Resim** — jpg, png, webp, avif arası dönüşüm; toplu küçültme; metadata silme
- **Döküman** — Word, Excel, PowerPoint → PDF; PDF birleştir, küçült, metin çıkar
- **Arşiv** — zip, rar, 7z, tar.gz aç ve oluştur

## Kurulum

```bash
chmod +x kur kaldir
./kur
```

`./kur` script'i sisteminizi tespit eder, gerekli paketleri kurar ve uygulamayı sisteme yerleştirir. Sonra **uygulama menüsünden "Dosya Dönüştürücü"** ile açılır — terminale ihtiyacın yok.

Kurulumdan sonra `mediapanel` klasörünü silebilirsin.

## Desteklenen sistemler

Arch · Manjaro · EndeavourOS · Debian · Ubuntu · Mint · Pop!_OS · Fedora · openSUSE

## Kaldırma

```bash
./kaldir
```

## Sorun mu çıktı?

- **`Permission denied`** → `chmod +x kur kaldir`
- **Menüde görünmüyor** → oturumu kapat-aç
- **PyQt6 hatası** → `./kur` script'i zaten pip ile fallback yapar, tekrar çalıştır

## Gizlilik

Hiçbir dosya internete gönderilmez. Tüm dönüşümler bilgisayarında olur.
