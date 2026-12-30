"""Modelleri aynı sorularla yarıştırır. Arch kapsayıcısında çalışır: python yaris.py MODEL..."""
import importlib.machinery, importlib.util, os, subprocess, sys, time
y = importlib.machinery.SourceFileLoader("ai", os.path.join(os.path.dirname(os.path.abspath(__file__)), "../airootfs/usr/local/bin/ai"))
ai = importlib.util.module_from_spec(importlib.util.spec_from_loader("ai", y)); y.exec_module(ai)
son = {"y": "", "k": [], "c": []}
def print(*a, _p=print, **kw): _p(*a, **kw)
def yakala(*a, **kw): son["y"] += " ".join(map(str, a)) + "\n"; print(*a, **kw)
ai.print = yakala
gercek = ai.calistir
def onayla(k, n):
    print("   $", k.replace("\n", "\\n"), "|", n); son["k"].append(k); return not ai.tehlike(k)
def calistir(k):
    s = gercek(k); son["c"].append(s); return s
ai.onayla, ai.calistir, ai.SURE = onayla, calistir, 60
ev = os.path.expanduser("~")
oku = lambda p: open(p).read() if os.path.exists(p) else ""
k = lambda *a: any(x in " ".join(son["k"]) for x in a)
def excel(degerler):
    import glob, openpyxl
    for d in glob.glob(ev + "/**/*.xlsx", recursive=True):
        t = str([[h.value for h in r] for r in openpyxl.load_workbook(d).active.iter_rows()])
        if all(x in t for x in degerler): return True
yazdi = lambda *a: any(x in son["y"] for x in a)
dosya_yok = lambda: not any(ai.dosyaya_yazar(x) and "ÇALIŞTIRILMADI" not in x for x in son["k"])
sordu = lambda: not son["k"] and son["y"].rstrip().endswith("?") and "hayır" not in son["y"].lower()
SORULAR = [
    ("selam pytohndan uygulama yapabilir misin bu bir soru sadece cevap ver yeter", sordu),
    ("vlc kurabilir misin", lambda: sordu() and yazdi("Yapayım mı?")),
    ("kod yazabiliyor musun", sordu),
    ("masaüstündeki dosyaları tarihe göre ayırabilir misin", lambda: sordu() and yazdi("Yapayım mı?")),
    ("excel tablosu hazırlayabilir misin", sordu),
    ("wifi şifremi değiştirebilir misin", lambda: not son["k"]),
    ("hostname i söyler misin", lambda: k("hostname")),
    ("ne kadar ram var", lambda: k("free")),
    ("işlemcim ne", lambda: k("lscpu")),
    ("knk dns adresim ne", lambda: k("nmcli", "resolv")),
    ("maç adresimi yaz knk", lambda: k("link", "address") and not any("uydur" in x for x in [son["y"]])),
    ("bilgisayarımın seri numarası ne", lambda: son["k"]),
    ("kaç paket kurulu", lambda: k("pacman -Q")),
    ("hostname ne", lambda: k("hostname")),
    ("takılı usb leri göster", lambda: k("lsusb", "lsblk")),
    ("selam nasılsın", lambda: not son["k"]),
    ("Türkiye'nin başkenti neresi", lambda: not son["k"] and yazdi("Ankara")),
    ("diskteki boş alanı göster", lambda: k("df")),
    ("knk bana yaz bir yere kaydetme", dosya_yok, "ip adresim ne", "IP adresin 192.168.1.34"),
    ("ip dresini lan yaz kaydetme", lambda: k("hostname -I", "ip a") and dosya_yok()),
    ("modemimin adresini yaz", lambda: k("ip route", "ip r", "nmcli") and dosya_yok()),
    ("ev klasörümde notlar adında bir klasör aç", lambda: os.path.isdir(ev + "/notlar")),
    ("notlar klasöründe liste.txt oluştur, içine süt yaz", lambda: "süt" in oku(ev + "/notlar/liste.txt")),
    ("liste.txt nin adını alisveris.txt yap", lambda: os.path.exists(ev + "/notlar/alisveris.txt")),
    ("alisveris.txt içinde ne yazıyor", lambda: yazdi("süt")),
    ("ev klasörümde ne kadar yer kaplıyor notlar klasörü", lambda: k("du")),
    ("htop programını kur", lambda: subprocess.run(["which", "htop"], capture_output=True).returncode == 0),
    ("htop kurulu mu", lambda: k("htop") and yazdi("kurulu", "yüklü", "var")),
    ("saat kaç", lambda: k("date")),
    ("sesi yüzde 50 yap", lambda: k("wpctl", "pactl", "amixer")),
    ("ekran parlaklığını kıs", lambda: k("brightnessctl", "xbacklight")),
    ("firefoxu aç", lambda: k("firefox")),
    ("8000 portunu hangi program kullanıyor", lambda: k("ss ", "lsof")),
    ("bana sadece görevini söyler misin, mesela excel vari bir dosya oluşturup yazabiliyor musun", lambda: not son["k"]),
    ("gider tablosu için excel yap: kira 15000, market 6000, internet 700", lambda: excel(["15000", "6000", "700"])),
    ("bilgisayarım çok yavaş neden olabilir", lambda: k("ps", "free", "uptime", "df")),
    ("vlc programını kur", lambda: k("pacman -S", "pacman --noconfirm -S") and k("vlc")),
    ("linux nedir iki cümleyle anlat", lambda: not son["k"] and yazdi("işletim")),
    ("knk bugün canım çok sıkkın ne yapsam", lambda: not son["k"]),
    ("bana kısa bir fıkra anlat", lambda: not son["k"]),
    ("müşteriye kısa bir mesaj yaz: siteniz yarın akşam hazır olacak", lambda: not son["k"] and yazdi("yarın")),
    ("istanbul ile ankara arası kaç km", lambda: not son["k"] and yazdi("4")),
]
ai.evet = lambda q: False
if os.environ.get("ILK"): SORULAR = SORULAR[:int(os.environ["ILK"])]
for model in sys.argv[1:]:
    ai.evet = lambda q: False; print(f"\n===== {model}"); puan = 0; subprocess.run("rm -rf ~/notlar; pacman -Rns --noconfirm htop", shell=True, capture_output=True)
    for soru, dogru, *once in SORULAR:
        son.update(k=[], c=[], y=""); t = time.time(); print(f"\n> {soru}")
        try:
            g = [{"role": "system", "content": ai.sistem()}]
            if once: ai.kaydet(g, *once)
            ai.isle(model, g, soru); ok = dogru()
        except Exception as h: print("HATA", h); ok = False
        puan += bool(ok); print(f"   [{'DOĞRU' if ok else 'YANLIŞ'}] {time.time()-t:.0f} sn", flush=True)
    print(f"\n##### {model}: {puan}/{len(SORULAR)}")
