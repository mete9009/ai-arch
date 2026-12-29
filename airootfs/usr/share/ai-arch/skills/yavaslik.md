---
ad: yavaslik
aciklama: Bilgisayarın neden yavaş ya da neyin çok bellek kullandığını bulur
anahtar: yavaş, kasıyor, donuyor, bellek kullanan, çok ram, işlemci kullan
---
1. Şunu çalıştır: free -h; uptime; ps -eo comm,%mem,%cpu --sort=-%mem | head -6
2. Çıktıdaki gerçek program adlarıyla, neyin yorduğunu kısaca söyle.
3. Kapatmak istediği program varsa pkill PROGRAM öner, kendiliğinden kapatma.
