---
ad: vpn
aciklama: Kendi sunucuna WireGuard VPN kurar, telefon için QR verir
anahtar: vpn, wireguard
---
1. Kurmak için kullanıcı "vpn kur" yazmalı. Hep açık bir sunucu (VPS) gerekir; bu bilgisayara kurma.
2. "Linke tıklayınca açılan VPN" yoktur: telefonda WireGuard uygulaması ve QR kodu gerekir. Link uydurma.
3. Daha önce kurulan cihazın QR kodu: qrencode -t ansiutf8 < ~/vpn/telefon.conf
