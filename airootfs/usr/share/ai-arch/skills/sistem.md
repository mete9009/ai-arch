---
ad: sistem
aciklama: RAM, disk, işlemci, ekran kartı, pil, sıcaklık, saat, model bilgisi
anahtar: ram, bellek, belleğ, boş alan, boş yer, diskte, disk alan, depolama, işlemci, cpu, ekran kart, gpu, pil, şarj, batarya, sıcaklı, kaç derece, saat kaç, saati, tarih, bugün gün, seri no, seri num, çekirdek, kernel, sürüm, hostname, bilgisayar adı, bilgisayarın ad, bilgisayarımın, laptop model, özellikleri, kaç paket, takılı, usb, ne kadar süredir açık, çözünürlü
komut: evet
---
İsteğe uyan TEK satırı seç:
- RAM: free -h | awk '/Mem/{print "toplam " $2 ", kullanılabilir " $NF}'   (Gi = GB)
- En çok bellek ya da işlemci kullananlar: ps -eo comm,%mem,%cpu --sort=-%mem | head -6
- Boş disk alanı: echo "$(df -h ~ --output=avail | tail -1) boş, $(df -h ~ --output=used | tail -1) dolu, toplam $(df -h ~ --output=size | tail -1)"   (G = GB)
- İşlemci: lscpu | grep 'Model name'; nproc
- Ekran kartı: lspci | grep -Ei 'vga|3d'; nvidia-smi --query-gpu=name,memory.total,memory.used --format=csv
- Pil: grep . /sys/class/power_supply/BAT*/{capacity,status}
- Sıcaklık: paste <(cat /sys/class/thermal/thermal_zone*/type) <(cat /sys/class/thermal/thermal_zone*/temp)   (1000'e böl; x86_pkg_temp işlemcidir)
- Saat ve tarih: date '+%H:%M, %d.%m.%Y %A'
- Bilgisayarın markası ve modeli: cat /sys/class/dmi/id/sys_vendor /sys/class/dmi/id/product_name
- Seri numarası: sudo cat /sys/class/dmi/id/product_serial
- Bilgisayarın adı: cat /etc/hostname
- Çekirdek sürümü: uname -r
- Kaç paket kurulu: pacman -Q | wc -l
- Takılı USB'ler: lsusb; lsblk -o NAME,SIZE,MODEL,TRAN
- Ne zamandır açık: uptime -p
- Ekran çözünürlüğü: xrandr | grep ' connected'
