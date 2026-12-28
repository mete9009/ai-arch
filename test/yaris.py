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
]
for model in sys.argv[1:]:
    print(f"\n===== {model}"); puan = 0; subprocess.run("rm -rf ~/notlar; pacman -Rns --noconfirm htop", shell=True, capture_output=True)
    for soru, dogru in SORULAR:
        son.update(k=[], c=[]); t = time.time(); print(f"\n> {soru}")
        try: ai.tur(model, [{"role": "system", "content": ai.sistem()}, {"role": "user", "content": soru}]); ok = dogru()
        except Exception as h: print("HATA", h); ok = False
        puan += ok; print(f"   [{'DOĞRU' if ok else 'YANLIŞ'}] {time.time()-t:.0f} sn", flush=True)
    print(f"\n##### {model}: {puan}/{len(SORULAR)}")
