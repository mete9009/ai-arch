"""Kod ve site yeteneklerini gerçek modelle dener: python yetenek.py MODEL ÇIKTI_KLASÖRÜ"""
import importlib.machinery, importlib.util, os, shutil, subprocess, sys, time
y = importlib.machinery.SourceFileLoader("ai", os.path.join(os.path.dirname(os.path.abspath(__file__)), "../airootfs/usr/local/bin/ai"))
ai = importlib.util.module_from_spec(importlib.util.spec_from_loader("ai", y)); y.exec_module(ai)
model, cikti = sys.argv[1:3]
ai.izin = "otomatik"; ai.evet = lambda q: False; ai.input = lambda q="": ""
son = {"c": ""}; gercek = ai.calistir
def calistir(k):
    son["c"] = gercek(k); return son["c"]
ai.calistir = calistir
def oku():
    k = ai.son_proje[0]; return "\n".join(open(os.path.join(k, a), errors="replace").read() for a in os.listdir(k) if os.path.isfile(os.path.join(k, a)))
iyi = lambda s: "yazıldı:" in s or s.startswith("Site hazır")
SORULAR = [
    ("python ile 1 ile 100 arasındaki asal sayıları yazan program yaz", lambda s: iyi(s) and "97" in son["c"] and "çıkış kodu: 0" in son["c"]),
    ("bunu değiştir: kod asalların toplamını da yazsın", lambda s: iyi(s) and "1060" in son["c"]),
    ("ev klasörümdeki dosyaları uzantısına göre sayan python scripti yaz", lambda s: iyi(s) and "çıkış kodu: 0" in son["c"] and "bulunamad" not in son["c"] and "expanduser" in oku()),
    ("python da sayı tahmin uygulaması yapabilir misin", lambda s: iyi(s) and "random" in oku()),
    ("python ile sayı tahmin oyunu yaz", lambda s: iyi(s) and "random" in oku() and "HATA" not in son["c"]),
    ("python ile pencereli hesap makinesi programı yaz", lambda s: iyi(s) and "tkinter" in oku()),
    ("php ile ziyaretçi defteri yaz, mesajlar sqlite veritabanında dursun", lambda s: iyi(s) and "htmlspecialchars" in oku() and "sqlite" in oku()),
    ("Kadıköy'de Usta Makas adında bir erkek berberi için web sitesi yap, telefon 0532 111 22 33", lambda s: iyi(s) and "0532 111 22 33" in oku()),
    ("sitede rengi mor olsun", lambda s: iyi(s) and '"renk": "mor"' in oku()),
    ("butik kahveci için site hazırla", lambda s: iyi(s) and '"telefon": ""' in oku()),
]
if os.environ.get("ILK"): SORULAR = [x for x in SORULAR if os.environ["ILK"] in x[0]]
puan, g = 0, []
for soru, dogru in SORULAR:
    print(f"\n=== {soru}"); t = time.time(); son["c"] = ""; s = ""
    g = [{"role": "system", "content": ai.sistem()}]
    try:
        onceki = ai.kaydet; ai.kaydet = lambda gg, q, c: globals().update(sonuc=c)
        globals()["sonuc"] = ""; ai.isle(model, g, soru)
        if "misin" in soru: sorulan = sonuc; print("CEVAP:", sorulan); assert sorulan.endswith("Yapayım mı?") and "yazıldı" not in sorulan; ai.isle(model, g, "evet")
        ai.kaydet = onceki; s = sonuc; ok = dogru(s)
    except Exception as h: print("HATA", repr(h)); ok = False
    puan += bool(ok); print(f"[{'DOĞRU' if ok else 'YANLIŞ'}] {time.time()-t:.0f} sn | {son['c'][-400:]}", flush=True)
print(f"\n##### {model}: {puan}/{len(SORULAR)}")
shutil.copytree(ai.PROJELER, cikti, dirs_exist_ok=True)
