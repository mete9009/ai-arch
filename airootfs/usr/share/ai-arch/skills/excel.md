---
ad: excel
aciklama: Excel tablosu hazırlar
anahtar: excel, xlsx, tablo, çizelge, gider, bütçe
---
1. Tabloda ne olacağı belliyse hemen yap; hiç belli değilse eylem "cevap" ile sütunları sor.
2. Dosyayı python ve openpyxl ile ev klasöründe oluştur. Tek komut, şu biçimde:
python - <<'SON'
from openpyxl import Workbook
from openpyxl.styles import Font
wb = Workbook(); ws = wb.active
ws.append(["Kalem", "Tutar"])
for satir in [["Kira", 100], ["Market", 50]]: ws.append(satir)
ws.append(["Toplam", f"=SUM(B2:B{ws.max_row})"])
for h in ws[1]: h.font = Font(bold=True)
wb.save("gider.xlsx"); print("gider.xlsx kaydedildi")
SON
3. Sonra aç: setsid -f libreoffice --calc ~/gider.xlsx
4. Sayılar kullanıcıdan gelmediyse örnek olduklarını söyle.
