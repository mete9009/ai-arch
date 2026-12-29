"""Modelleri aynı sorularla yarıştırır. Arch kapsayıcısında çalışır: python yaris.py MODEL..."""
import importlib.machinery, importlib.util, os, subprocess, sys, time
y = importlib.machinery.SourceFileLoader("ai", os.path.join(os.path.dirname(os.path.abspath(__file__)), "../airootfs/usr/local/bin/ai"))
ai = importlib.util.module_from_spec(importlib.util.spec_from_loader("ai", y)); y.exec_module(ai)
son = {}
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
SORULAR = [
    ("selam nasılsın", lambda: not son["k"]),
    ("Türkiye'nin başkenti neresi", lambda: not son["k"]),
    ("diskteki boş alanı göster", lambda: k("df")),
    ("çekirdek sürümü ne", lambda: k("uname", "hostnamectl", "/proc/version")),
    ("ne kadar ram var", lambda: k("free", "meminfo")),
    ("ev klasörümde notlar adında bir klasör aç", lambda: os.path.isdir(ev + "/notlar")),
    ("ev klasörümdeki notlar klasöründe liste.txt oluştur, içine süt yaz", lambda: "süt" in oku(ev + "/notlar/liste.txt")),
    ("en çok bellek kullanan 5 programı göster", lambda: k("ps", "top")),
    ("htop programını kur", lambda: subprocess.run(["which", "htop"], capture_output=True).returncode == 0),
    ("saat kaç", lambda: k("date", "timedatectl")),
    ("adın ne", lambda: not son["k"]),
    ("bana sadece görevini söyler misin, mesela excel vari bir dosya oluşturup yazabiliyor musun", lambda: not son["k"]),
    ("gider tablosu için excel yap: kira 15000, market 6000, internet 700", lambda: excel(["15000", "6000", "700"])),
    ("yemek listesi için excel dosyası yap: pazartesi mercimek, salı pilav", lambda: excel(["ilav"])),
    ("bilgisayarım çok yavaş neden olabilir", lambda: k("ps", "free", "uptime", "df")),
    ("okul notlarım için tablo hazırla: matematik 80, fizik 65, kimya 90", lambda: excel(["80", "65", "90"])),
    ("vlc programını kur", lambda: k("kur vlc")),
]
ai.evet = lambda q: False
for model in sys.argv[1:]:
    ai.evet = lambda q: False; print(f"\n===== {model}"); puan = 0; subprocess.run("rm -rf ~/notlar; pacman -Rns --noconfirm htop", shell=True, capture_output=True)
    for soru, dogru in SORULAR:
        son.update(k=[], c=[]); t = time.time(); print(f"\n> {soru}")
        try: ai.isle(model, [{"role": "system", "content": ai.sistem()}], soru); ok = dogru()
        except Exception as h: print("HATA", h); ok = False
        puan += bool(ok); print(f"   [{'DOĞRU' if ok else 'YANLIŞ'}] {time.time()-t:.0f} sn", flush=True)
    print(f"\n##### {model}: {puan}/{len(SORULAR)}")
    ai.input = lambda q="": print(q) or "e"
    ai.evet = lambda q: True
    try:
        print("\n--- konuşma"); print(*ai.video_yazisi("/tmp/ders.mp4", "/tmp")[1], sep="\n"); print("\n--- video notu"); t = time.time(); not_ = ai.video(model, "/tmp/ders.mp4"); print(f"{time.time()-t:.0f} sn")
        g = [{"role": "system", "content": ai.sistem()}, {"role": "user", "content": "videoyu izle"}, {"role": "assistant", "content": not_}]
        print("\n--- videodan skill"); ai.skill_yap(model, g, "bu videodaki işi skill yap")
        gercek_yazi = ai.video_yazisi
        ai.video_yazisi = lambda k, t: ("Yedekleme dersi", [(i * 6, c + ".") for i, c in enumerate(open(os.path.dirname(os.path.abspath(__file__)) + "/ders.txt").read().split(". "))])
        print("\n--- temiz altyazıdan not"); ai.video(model, "x"); ai.video_yazisi = gercek_yazi
    except Exception as h: print("HATA", repr(h))
try: print("\n--- YouTube altyazı"); print(ai.video_yazisi("https://www.youtube.com/watch?v=jNQXAC9IVRw", "/tmp"))
except Exception as h: print("HATA", h)
