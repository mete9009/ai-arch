---
ad: ses-ekran
aciklama: Ses, parlaklık, bluetooth ve ikinci monitör ayarı
anahtar: sesi, ses seviye, sesini, parlaklı, bluetooth, kulaklı, ikinci ekran, ikinci monitör, monitör
komut: evet
---
İsteğe uyan TEK satırı seç (sayı verilmediyse 50% kullan):
- Sesi ayarla: wpctl set-volume @DEFAULT_AUDIO_SINK@ 50%
- Sesi aç ya da kıs: wpctl set-volume @DEFAULT_AUDIO_SINK@ 10%+   (kısmak için 10%-)
- Sesi kapat: wpctl set-mute @DEFAULT_AUDIO_SINK@ 1   (geri açmak için 0)
- Ses kaçta: wpctl get-volume @DEFAULT_AUDIO_SINK@
- Parlaklık: sudo brightnessctl set 50%   (kısmak için 20%-, artırmak için +20%)
- Bluetooth ya da kulaklık bağla: setsid -f blueman-manager   (açılan pencereden cihazı seçmesini söyle)
- İkinci monitör: ekran uzat   (aynı görüntü için: ekran ayna)
