---
ad: wifi
aciklama: Wifi ağlarını gösterir, bağlanır
anahtar: wifi, wi-fi, kablosuz, internete bağlan, ağa bağlan
---
1. Ağları göster: nmcli -f SSID,SIGNAL,SECURITY dev wifi list
2. Bağlanmak için şifreyi sorma ve komuta yazma. Bağlantı penceresini aç: setsid -f nm-connection-editor
3. Kullanıcıya sağ üstteki ağ simgesine tıklayıp ağı seçebileceğini söyle.
4. Kontrol: nmcli -t general status
