"""Eski ISO'yu kalıcı alanla kurup guncelle ile yükseltir; açılışı, girişi, iki monitörü dener. (temel: sanal.py)
ISO'yu taklit bir USB'den sanal makinede açar, komutları dener, ekran görüntüsü alır."""
import os, re, shutil, socket, subprocess, time
os.makedirs("sonuc", exist_ok=True)
USB = "usb.img"
shutil.copy("/usr/share/OVMF/OVMF_VARS_4M.fd", "vars.fd")
rapor = open("sonuc/rapor.txt", "w")

def yaz(*a):
    print(*a, flush=True); print(*a, file=rapor, flush=True)

class Makine:
    def __init__(self, ad, ek):
        self.ad = ad
        for f in ("mon", "ser"):
            if os.path.exists(f): os.remove(f)
        self.p = subprocess.Popen(["qemu-system-x86_64", "-enable-kvm", "-cpu", "host", "-smp", "4", "-m", "9G", "-machine", "q35",
            "-drive", f"if=none,id=u,file={USB},format=raw", "-device", "qemu-xhci", "-device", "usb-storage,drive=u,removable=on,bootindex=1",
            "-drive", "if=none,id=ic,file=ic.img,format=raw", "-device", "ide-hd,drive=ic", "-device", "virtio-vga,max_outputs=2,id=ek", "-display", "none", "-nic", "user,model=virtio",
            "-monitor", "unix:mon,server=on,wait=off", "-serial", "unix:ser,server=on,wait=off"] + ek)
        time.sleep(2)
        self.m, self.s = (socket.socket(socket.AF_UNIX) for _ in "ab")
        self.m.connect("mon"); self.s.connect("ser")
    def mon(self, k):
        self.m.sendall((k + "\n").encode()); time.sleep(0.3)
    def foto(self, ad, ekran=""):
        self.mon(f"screendump {os.getcwd()}/e.ppm {ekran}"); time.sleep(1.5)
        subprocess.run(["convert", "e.ppm", f"sonuc/{ad}.png"]); yaz("[foto]", ad)
    def tus(self, metin):
        for c in metin:
            self.mon("sendkey " + {"\n": "ret", " ": "spc"}.get(c, c))
    def oku(self, desen, sure):
        self.s.settimeout(2); b = ""; son = time.time() + sure
        while time.time() < son:
            try: b += self.s.recv(65536).decode(errors="replace")
            except socket.timeout: pass
            if re.search(desen, b): return b, True
        return b, False
    def kabuk(self, k, sure=60):
        self.s.sendall((k + "; echo BIT''TI:$?\n").encode())
        b, ok = self.oku(r"BITTI:\d+", sure)
        b = re.sub(r"\x1b[\[\]][0-9;?=]*[a-zA-Z\\]?|\r", "", b)
        yaz(f"\n$ {k}\n{b.strip()}" + ("" if ok else "\n!! SÜRE DOLDU"))
    def kapat(self):
        self.mon("system_powerdown")
        try: self.p.wait(60)
        except subprocess.TimeoutExpired: self.mon("quit"); self.p.wait(20)

os.truncate(USB, 24 * 1024**3)
subprocess.run("truncate -s 64M ic.img && mkfs.ext4 -q -F -L WINDOWS ic.img", shell=True, check=True)
subprocess.Popen(["python3", "-m", "http.server", "8099"], cwd=".")
UEFI = ["-drive", "if=pflash,format=raw,readonly=on,file=/usr/share/OVMF/OVMF_CODE_4M.fd", "-drive", "if=pflash,format=raw,file=vars.fd"]


subprocess.run("mkdir -p bag cek && sudo mount -o loop,ro -t iso9660 usb.img bag && cp bag/arch/boot/x86_64/*linux* cek/ && ls bag/boot > cek/liste && sudo umount bag", shell=True, check=True)
uuid = next(f[:-5] for f in open("cek/liste").read().split() if f.endswith(".uuid"))
def dogrudan(ad, cow, ek=[]):
    v = Makine(ad, ["-kernel", "cek/vmlinuz-linux", "-initrd", "cek/initramfs-linux.img", "-append",
        f"archisobasedir=arch archisosearchuuid={uuid} copytoram=n {cow} systemd.debug_shell=ttyS0"] + ek)
    time.sleep(70); v.s.sendall(b"\n"); time.sleep(2); v.kabuk("export TERM=dumb PAGER=cat SYSTEMD_COLORS=0; stty -echo cols 160"); return v
yaz("== 1. Kalıcı alan")
v = dogrudan("kur", "cow_spacesize=4G"); v.kabuk("echo EVET | kalici-kur", 180); v.kapat()
yaz("== 2. İlk kalıcı açılış ve güncelleme")
v = dogrudan("yukselt", "cow_label=AIKALICI")
v.tus("1234\n"); time.sleep(2); v.tus("1234\n"); time.sleep(3); v.tus("h\n"); time.sleep(40); v.foto("01-eski-masaustu")
ESKI = "c9a7d5e"  # pacman paketinden önceki son sürüm
v.kabuk(f"curl -fsSL https://raw.githubusercontent.com/mete9009/ai-arch/{ESKI}/airootfs/usr/local/bin/guncelle -o /tmp/g; AI_ARCH_ADRES=https://codeload.github.com/mete9009/ai-arch/tar.gz/{ESKI} bash /tmp/g </dev/null 2>&1 | tail -4; ls /usr/local/bin", 500)
v.kabuk("env LANG=tr_TR.UTF-8 AI_ARCH_ADRES=http://10.0.2.2:8099/yeni.tgz AI_ARCH_DEPO=http://10.0.2.2:8099/depo guncelle </dev/null 2>&1 | tail -30", 500)
v.kabuk("pacman -Q ai-arch; pacman -Qkk ai-arch; ls /usr/local/bin; tail -8 /etc/pacman.conf; ls -l /etc/pacman.d/hooks; grep MODEL /etc/ai/ayar.conf")
shutil.copytree("depo2", "depo", dirs_exist_ok=True)
v.kabuk("runuser -u kullanici -- env LANG=tr_TR.UTF-8 sudo -n true; echo; env LANG=tr_TR.UTF-8 pacman -Syu --noconfirm > /tmp/syu 2>&1; echo kod:$?; grep -iE 'hata|error|uyarı|warning' /tmp/syu | head -20; tail -25 /tmp/syu; pacman -Q ai-arch; df -h / | tail -1", 1500)
time.sleep(8); v.foto("02-guncel-masaustu")
v.kabuk("systemctl is-enabled lightdm plymouth-poweroff nvidia-ekran; systemctl get-default; cat /home/kullanici/.bash_profile; systemctl cat plymouth-start plymouth-quit plymouth-quit-wait lightdm | grep -v '^#'; ls -la /home/kullanici/*/ | head -40")
v.kabuk("mkdir -p /mnt/e; mount /dev/sda2 /mnt/e || mount /dev/sdb2 /mnt/e; cat /mnt/e/loader/entries/0*.conf; ls /mnt/e/loader/entries; umount /mnt/e; modinfo nvidia_drm | grep -E 'alias|modeset'; grep -rs nvidia /usr/lib/modprobe.d /usr/lib/modules-load.d /usr/share/X11/xorg.conf.d | head")
v.kapat()
yaz("== 3. Menüden açılış: animasyon ve giriş ekranı, iki ekran kartı")
v = Makine("animasyon", UEFI)
time.sleep(8); v.foto("03-menu"); v.tus("\n")
for i in range(28): time.sleep(.1); v.foto(f"04-acilis-{i:02d}")
time.sleep(25); v.foto("05-giris"); v.foto("05-giris-ek", "ek 1"); v.tus("1234\n"); time.sleep(45); v.foto("06-masaustu"); v.foto("06-masaustu-ek", "ek 1"); v.kapat()
yaz("== 4. Ayrıntılar")
v = dogrudan("ayrinti", "cow_label=AIKALICI")
v.foto("07-giris"); v.tus("1234\n"); time.sleep(40)
v.kabuk("systemctl --failed --no-pager; journalctl -b -u lightdm -u plymouth-start -u plymouth-quit --no-pager | tail -30; systemd-analyze")
U = "runuser -u kullanici -- env LANG=tr_TR.UTF-8 HOME=/home/kullanici DISPLAY=:0 XAUTHORITY=/home/kullanici/.Xauthority DBUS_SESSION_BUS_ADDRESS=unix:path=/run/user/1000/bus"
v.kabuk("echo on > /sys/class/drm/card0-Virtual-2/status || echo on > /sys/class/drm/card1-Virtual-2/status; udevadm trigger -c change -s drm; sleep 6; ls /sys/class/drm"); v.foto("07b-takinca-ek", "ek 1")
v.kabuk(f"cat /home/kullanici/.config/ai-arch/ekran.log; {U} xrandr; {U} xrandr --listproviders; {U} ekran rapor; {U} xfconf-query -c displays -lv")
v.kabuk(f"pkill -f title=AI; sleep 2; {U} gio info /home/kullanici/*/ai-arch.desktop | grep -i -E 'checksum|name'; {U} setsid -f ai-ac"); time.sleep(12); v.foto("08-ai-yeniden")
v.kabuk(f"{U} ekran ayna"); time.sleep(3); v.foto("09-ayna"); v.foto("09-ayna-ek", "ek 1"); v.kabuk(f"{U} ekran uzat"); time.sleep(3); v.foto("10-uzat-ek", "ek 1")
yaz("-- giriş ekranı bozulursa yazılı girişe dönüyor mu")
v.kabuk("chmod -x /usr/bin/lightdm; systemctl restart lightdm; sleep 25; systemctl is-active lightdm getty@tty1; fgconsole; chmod +x /usr/bin/lightdm"); v.foto("11-yedek-giris")
v.kapat(); yaz("== bitti")
