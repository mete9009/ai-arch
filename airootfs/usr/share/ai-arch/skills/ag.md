---
ad: ag
aciklama: IP, MAC, DNS, modem adresi, internet ve port kontrolü
anahtar: ip adres, ip dres, ipm, ip , mac adres, maç adres, mac , fiziksel adres, dns, modem adres, modemin, modemimin, gateway, internet var, internet çalış, internetim, internet hız, ping, port, ağ kart
komut: evet
---
İsteğe uyan TEK satırı seç:
- IP adresi: echo "yerel: $(hostname -I)"; echo "internette görünen: $(curl -s4m5 https://api.ipify.org)"
- MAC adresi: ip -br link | grep -v LOOPBACK   (3. sütun MAC adresidir; wl ile başlayan wifi, en ile başlayan kablodur)
- Modem adresi: ip route | grep default
- DNS: nmcli dev show | grep DNS
- İnternet var mı: ping -c 2 -W 3 archlinux.org
- İnternet hızı: curl -so /dev/null -w '%{speed_download}' https://speed.cloudflare.com/__down?bytes=25000000   (çıkan sayı bayt/saniye; 125000'e bölünce Mbit olur)
- Bir portu kim kullanıyor: sudo ss -tlnp | grep ':PORT '   (boş çıkarsa kimse kullanmıyor)
- Bağlı olunan wifi: nmcli -t -f NAME,TYPE con show --active
