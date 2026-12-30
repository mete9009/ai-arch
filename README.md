# ai-arch

USB'den açılan, içinde gömülü, sansürsüz ve internetsiz çalışan bir yapay zeka asistanı olan Arch Linux tabanlı sistem.
Asistanla Türkçe konuşursun; program kurar, Excel hazırlar, ayar yapar, videodan not çıkarır, yeni işleri öğrenir.

> **Deneme sürümü.** Henüz gerçek donanımda denenmedi. Model sansürsüzdür: zararlı isteği reddetmeyebilir, uyarmadan yanlış komut önerebilir. Çalıştırdığın her komutun sorumluluğu sende: okumadan onaylama ve önemli dosyalarının yedeğini al.

## Komutlar
- `ai`: yapay zekayla konuş. Tehlikeli gördüklerinde EVET yazmanı ister. Bu denetim her tehlikeli komutu yakalayamaz.
- İlk açılışta "sormadan yapayım mı?" der. Evet dersen normal işleri kendi yapar; silme, disk ve kapatmada yine sorar. Değiştirmek için `ai` içinde `izin` yaz.
- Excel: "gider için excel yap: kira 15000, market 6000"
- Video notu: linki ya da dosyayı ver, "izle, not al" de. Görüntüyü değil konuşmayı işler; notlar `~/Notlar` içine, konuşmanın tamamıyla birlikte kaydedilir.
- Skill: "bunu skill yap" ya da "skill yap: ...". Dosyalar `~/skills` içindedir, elle de ekleyebilirsin. `skiller` yazınca listeler.
- `sudo disk-yaz ac`: bilgisayarın iç diski (Windows) korunmak için salt okunur başlar, bu komut yazmayı açar.
- `sudo kalici-kur`: USB'nin boş kısmında kalıcı alan açar (bir kere yapılır).
- Modeli değiştirmek için `/etc/ai/ayar.conf` içindeki `MODEL=` satırını düzenle.

## Kurulum
1. [Releases](../../releases) bölümünden ISO'yu indir. Parçalıysa hepsini boş bir klasöre indir, orada birleştir: `cmd /c "copy /b *.parca* ai-arch.iso"`
2. Rufus ile en az 32 GB USB'ye yaz, sorarsa **DD** modunu seç. **USB'deki her şey silinir.**
3. BIOS'ta Secure Boot'u kapat, USB'den aç.
4. `sudo kalici-kur` çalıştır, yeniden başlat. Kalıcı modda ilk açılışta şifreni belirlersin.
5. `ai` yaz. Model ISO'nun içinde, indirme gerekmez.

Canlı modda kullanıcı `kullanici`, şifresi yoktur. USB şifreli değildir: eline geçiren, şifreyi bilmese de dosyaları okuyabilir.

## Model
[Qwen3.5 4B abliterated](https://huggingface.co/huihui-ai/Huihui-Qwen3.5-4B-abliterated) (huihui-ai), Alibaba'nın Qwen3.5 modelinden türetildi.

Ses tanıma: [Whisper small](https://huggingface.co/ggerganov/whisper.cpp) (OpenAI, MIT).

## Derleme
Actions > ISO derle > Run workflow.

## Lisans
Bu depodaki dosyalar MIT lisanslıdır. ISO'daki paketler ve indirilen modeller kendi lisanslarına tabidir.
Bu proje Arch Linux ekibiyle bağlantılı değildir ve onlar tarafından desteklenmez.

## Güncelleme

AI Arch bir pacman paketidir, güncellemesi her Arch'taki gibi:

    sudo pacman -Syu

Program kurmak `sudo pacman -S PROGRAM`, kaldırmak `sudo pacman -Rns PROGRAM`. Özel bir komut yoktur; AI da aynı komutları kullanır. Kendi skill'lerin (`~/skills`) ve dosyaların silinmez. Çekirdek USB'deki ISO'dan açıldığı için `linux` ve `nvidia` paketleri atlanır, yenisi yeni ISO ile gelir.

iso-3 ve öncesinde bir kere şunu çalıştır, sonra yukarıdaki komut yeter:

    curl -L https://github.com/mete9009/ai-arch/raw/kararli/kur | sudo bash

## Kod, site ve VPN

- `python ile sayı tahmin oyunu yaz`: yazar, dener, hatasını düzeltir. Projeler `~/projeler` içinde.
- `berber için web sitesi yap, telefon ...`: dört sayfalık PHP sitesi yapıp tarayıcıda açar.
- `vpn kur`: Debian/Ubuntu sunucuna WireGuard kurar, telefon için QR verir. Kaldırmak: `vpn-kur --kaldir root@SUNUCU`

## Görünüm ve ekranlar

- Açılışta şövalye animasyonu, ardından grafik giriş ekranı gelir (kalıcı modda, şifre belirlendikten sonra).
- Masaüstündeki **AI** simgesi yardımcıyı, **İkinci Ekran** simgesi bağlı monitörü açar. Terminalde: `ekran uzat`, `ekran ayna`, `ekran rapor`.
- `ai` içinde `türkçe model` yazınca Türkçesi daha iyi olan Gemma 4 (sansürsüz, 9,6 GB) iner ve varsayılan olur.

## Ona bir şey öğretmek

`ai` penceresine yaz, kapatıp açsan da unutmaz. Hepsi `~/ogrendiklerim` klasöründe durur.

- `öğren: fonksiyonlara her zaman Türkçe açıklama yaz` → bundan sonra uyar
- `öğren ornek.py` → o kodu örnek alır
- `ellerine sağlık` → son yazdığı programı örnek olarak saklar
- `ne öğrendin`, `unut 1` → listeler, siler

Kod yazarken daha büyük bir model kullanmak için: `kod modeli` (9 GB, ücretsiz; kalıcı mod ve 16 GB RAM ister, yavaş ama çok daha az yanılır).
