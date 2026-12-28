# ai-arch

USB'den açılan, içinde yerel çalışan bir yapay zeka asistanı olan Arch Linux tabanlı sistem.
Asistanla Türkçe konuşursun, o komutu önerir, sen onaylarsan çalışır.

> **Deneme sürümü.** Henüz gerçek donanımda denenmedi. Yapay zeka yanlış komut önerebilir: okumadan onaylama ve önemli dosyalarının yedeğini al.

## Komutlar
- `ai`: yapay zekayla konuş. Her komuttan önce sorar, tehlikeli gördüklerinde EVET yazmanı ister. Bu denetim her tehlikeli komutu yakalayamaz.
- `sudo kalici-kur`: USB'nin boş kısmında kalıcı alan açar (bir kere yapılır).
- Modeli değiştirmek için `/etc/ai/ayar.conf` içindeki `MODEL=` satırını düzenle.

## Kurulum
1. [Releases](../../releases) bölümünden ISO'yu indir. Parçalıysa Windows'ta birleştir: `copy /b DOSYA.iso.parca00+DOSYA.iso.parca01 ai-arch.iso`
2. Rufus ile en az 32 GB USB'ye yaz, sorarsa **DD** modunu seç. **USB'deki her şey silinir.**
3. BIOS'ta Secure Boot'u kapat, USB'den aç.
4. `sudo kalici-kur` çalıştır, yeniden başlat. Kalıcı modda ilk açılışta şifreni belirlersin.
5. İnternete bağlan, `ai` yaz. Model ilk seferde iner (yaklaşık 3 GB).

Canlı modda kullanıcı `kullanici`, şifresi yoktur. USB şifreli değildir: eline geçiren, şifreyi bilmese de dosyaları okuyabilir.

## Derleme
Actions > ISO derle > Run workflow.

## Lisans
Bu depodaki dosyalar MIT lisanslıdır. ISO'daki paketler ve indirilen modeller kendi lisanslarına tabidir.
Bu proje Arch Linux ekibiyle bağlantılı değildir ve onlar tarafından desteklenmez.
