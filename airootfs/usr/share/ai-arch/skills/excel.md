---
ad: excel
aciklama: Excel tablosu hazırlar
anahtar: excel, xlsx, tablo, çizelge, bütçe
---
1. Tabloda ne olacağı hiç belli değilse eylem "cevap" ile sütunları sor. "Yapabilir misin" sorusuna sadece cevap ver.
2. Belliyse tek komutla yap ve aç. Sütunlar ; ile ayrılır, toplamı kendisi ekler:
tablo ~/gider.xlsx "Kalem;Tutar" "Kira;15000" "Market;6000" && setsid -f libreoffice --calc ~/gider.xlsx
3. Kullanıcının vermediği sayıyı uydurma; örnek koyduysan örnek olduğunu söyle.
