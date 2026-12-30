---
ad: dosya
aciklama: Dosya ve klasör listeler, açar, taşır, adını değiştirir
anahtar: klasör, dosyala, dosyayı, dosyanın, adını, taşı, kopyala, içinde ne yaz, içinde ne var, ne var, listele, .txt
komut: evet
---
Yolu bilmiyorsan önce bul: find ~ -iname '*AD*' -not -path '*/.*'
- Klasörde ne var: ls -lh KLASÖR
- Klasör aç: mkdir -p KLASÖR
- Dosya oluşturup içine yaz: echo 'METİN' > KLASÖR/DOSYA   (metni Türkçe harfleriyle aynen yaz)
- Oku: cat DOSYA
- Adını değiştir: mv KLASÖR/ESKİ KLASÖR/YENİ
- Taşı: mv DOSYA KLASÖR/     Kopyala: cp -r DOSYA KLASÖR/
- Ne kadar yer kaplıyor: du -sh KLASÖR
- Zip aç: unzip DOSYA -d KLASÖR
Masaüstü: ~/Desktop ya da ~/Masaüstü, indirilenler: ~/Downloads ya da ~/İndirilenler
