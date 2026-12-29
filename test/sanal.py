"""ISO'yu taklit bir USB'den sanal makinede açar, komutları dener, ekran görüntüsü alır."""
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
            "-drive", "if=none,id=ic,file=ic.img,format=raw", "-device", "ide-hd,drive=ic", "-device", "virtio-vga", "-display", "none", "-nic", "user,model=virtio",
            "-monitor", "unix:mon,server=on,wait=off", "-serial", "unix:ser,server=on,wait=off"] + ek)
        time.sleep(2)
        self.m, self.s = (socket.socket(socket.AF_UNIX) for _ in "ab")
        self.m.connect("mon"); self.s.connect("ser")
    def mon(self, k):
        self.m.sendall((k + "\n").encode()); time.sleep(0.3)
    def foto(self, ad):
        self.mon(f"screendump {os.getcwd()}/e.ppm"); time.sleep(1.5)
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
shutil.copy("test/ders.txt", "sonuc/ders.txt")
subprocess.Popen(["python3", "-m", "http.server", "8099"], cwd=".")
UEFI = ["-drive", "if=pflash,format=raw,readonly=on,file=/usr/share/OVMF/OVMF_CODE_4M.fd", "-drive", "if=pflash,format=raw,file=vars.fd"]

yaz("== 1. USB'den normal açılış (UEFI)")
v = Makine("canli", UEFI)
time.sleep(9); v.foto("1-menu"); time.sleep(70); v.foto("2-masaustu")
v.tus("e\n"); time.sleep(3); v.tus("saat kac\n"); time.sleep(75); v.foto("3-ai-cevap"); v.tus("excel yap kalem 5 defter 20\n"); time.sleep(100); v.foto("3b-excel"); v.kapat()

yaz("== 2. Komut denemeleri")
subprocess.run("mkdir -p bag cek && sudo mount -o loop,ro -t iso9660 usb.img bag && cp bag/arch/boot/x86_64/*linux* cek/ && ls bag/boot > cek/liste && sudo umount bag", shell=True, check=True)
uuid = next(f[:-5] for f in open("cek/liste").read().split() if f.endswith(".uuid"))
opt = f"archisobasedir=arch archisosearchuuid={uuid} copytoram=n cow_spacesize=4G"
v = Makine("komut", ["-kernel", "cek/vmlinuz-linux", "-initrd", "cek/initramfs-linux.img", "-append", opt + " systemd.debug_shell=ttyS0"])
time.sleep(70); v.s.sendall(b"\n"); time.sleep(2)
v.kabuk("export TERM=dumb PAGER=cat SYSTEMD_COLORS=0; stty -echo cols 160")
v.kabuk("uname -r; locale; systemctl is-system-running; systemctl --failed --no-pager")
v.kabuk("systemctl status ollama --no-pager -n 15; ollama list; df -h / /run/archiso/cowspace")
v.kabuk("nmcli -t general status; ping -c1 -W5 archlinux.org | tail -2")
v.kabuk("ls -l /dev/disk/by-label; lsblk -o NAME,SIZE,TRAN,RM,LABEL,PARTTYPE")
v.kabuk("blockdev --getro /dev/sda /dev/sdb; mount /dev/disk/by-label/WINDOWS /mnt; touch /mnt/x; umount /mnt")
v.kabuk("echo EVET | disk-yaz ac; blockdev --getro /dev/disk/by-label/WINDOWS; disk-yaz kapat; blockdev --getro /dev/disk/by-label/WINDOWS")
v.kabuk("cat /etc/modprobe.d/rtw88.conf; systemctl is-active wifi-kapat; ls -l /usr/share/ai-arch; which whisper-cli yt-dlp ffmpeg libreoffice")
AI = "runuser -u kullanici -- env LANG=tr_TR.UTF-8 HOME=/home/kullanici ai"
v.kabuk(f"printf 'e\\nhtop programini kur\\nçık\\n' | {AI}", 400)
v.kabuk("which htop; pacman -Q sl; ls -l /home/kullanici/.config/ai-arch")
v.kabuk(f"printf 'sl programini kur\\nskiller\\nçık\\n' | {AI}", 400)
v.kabuk("which sl")
v.kabuk("echo EVET | kalici-kur", 180)
v.kabuk("lsblk -o NAME,SIZE,FSTYPE,LABEL")
v.kapat()

yaz("== 3. Kalıcı modda açılış")
v = Makine("kalici", UEFI)
time.sleep(9); v.foto("4-menu-kalici"); time.sleep(65); v.foto("5-ilk-sifre")
v.tus("1234\n"); time.sleep(2); v.tus("1234\n"); time.sleep(3); v.tus("h\n"); time.sleep(40); v.foto("6-kalici-masaustu"); v.kapat()
v = Makine("kalici2", UEFI)
time.sleep(75); v.foto("7-sifreli-giris"); v.tus("1234\n"); time.sleep(35); v.foto("8-giris-sonrasi"); v.kapat()
yaz("== bitti")
