"""Fotoğraftaki istek: var olan tkinter oyununu değiştirir, pencerenin açıldığına bakar, kodu yazdırır. python oyun.py MODEL"""
import importlib.machinery, importlib.util, os, sys, threading, time, subprocess
y = importlib.machinery.SourceFileLoader("ai", os.path.join(os.path.dirname(os.path.abspath(__file__)), "../airootfs/usr/local/bin/ai"))
ai = importlib.util.module_from_spec(importlib.util.spec_from_loader("ai", y)); y.exec_module(ai)
ai.izin = "otomatik"; ai.evet = lambda q: True; ai.onayla_proje = lambda *a: True
ILK = """import random
import tkinter as tk

hedef = random.randint(1, 100)

def tahmin_et():
    try:
        t = int(giris.get())
    except ValueError:
        sonuc.config(text="Sayı gir")
        return
    if t == hedef:
        sonuc.config(text="Doğru bildin!")
    elif t < hedef:
        sonuc.config(text=f"Daha büyük. Doğru sayı: {hedef}")
    else:
        sonuc.config(text=f"Daha küçük. Doğru sayı: {hedef}")

pencere = tk.Tk()
pencere.title("Sayı Tahmin")
tk.Label(pencere, text="1-100 arası tahmin et").pack()
giris = tk.Entry(pencere); giris.pack()
tk.Button(pencere, text="Tahmin Et", command=tahmin_et).pack()
sonuc = tk.Label(pencere, text=""); sonuc.pack()
pencere.mainloop()
"""
ISTEK = 'doğru ellerine sağlık oldu ama bana yukarıda direk sayıyı verdin ben 3 hak istetim 3 hakta bilemezsem ver ve bunu yukarı yazma bana message box ver ben oradan öğreniyim message boxda 2 seçenek olsun "Tamam" ve "Yeniden" tamamda oyun kapansın Yeniden de oyunu tekrar aynı şekilde oynıyayım'
# Oyuncu: üç kere yanlış tahmin yapar, çıkan kutuda Yeniden'e, ikinci turda Tamam'a basar
OYUNCU = """
import tkinter as tk, tkinter.messagebox as mb, tkinter.commondialog as cd, sys
kayit = []
def gez(w):
    yield w
    for c in w.winfo_children(): yield from gez(c)
kok = [None]; ilk_loop = tk.Misc.mainloop
def kutu(self, **k):
    kayit.append(("kutu", str(self.options)[:200], kok[0].adim)); print("KUTU", self.options, flush=True); return "retry" if len(kayit) == 1 else "cancel"
mb.Message.show = kutu
def oyna():
    r = kok[0]
    hepsi = [w for w in gez(r) if w.winfo_exists()]
    dug = [w for w in hepsi if isinstance(w, tk.Button) or w.winfo_class() == "TButton"]
    ust = [w for w in hepsi if isinstance(w, tk.Toplevel)]
    r.adim += 1
    if r.adim > 14: print("BİTMEDİ", flush=True); r.destroy(); return
    r.after(150, oyna)
    if ust:
        yz = [str(b.cget("text")) for b in gez(ust[0]) if b.winfo_class() in ("Button", "TButton")]
        print("PENCERE KUTUSU", yz, "adım", r.adim, flush=True); r.kutu += 1
        ad = "Yeniden" if r.kutu == 1 else "Tamam"
        sec = [b for b in gez(ust[0]) if b.winfo_class() in ("Button", "TButton") and ad.lower() in str(b.cget("text")).lower()]
        if sec: sec[0].invoke()
        return
    g = [w for w in hepsi if w.winfo_class() in ("Entry", "TEntry")]
    if g and dug:
        g[0].config(state="normal"); g[0].delete(0, "end"); g[0].insert(0, "1" if r.adim % 2 else "2"); print("TAHMİN", r.adim, [str(w.cget("text")) for w in hepsi if w.winfo_class() == "Label"], flush=True); dug[0].invoke()
def loop(self, *a):
    kok[0] = self.winfo_toplevel(); kok[0].adim = 0; kok[0].kutu = 0; self.after(300, oyna); ilk_loop(self, *a)
tk.Misc.mainloop = loop
import random; random.randint = lambda a, b: 77
"""
model = sys.argv[1]
for tur in range(int(os.environ.get("TUR", "4"))):
    k = f"/tmp/oyun{tur}"; os.makedirs(k, exist_ok=True); open(k + "/main.py", "w").write(ILK)
    def dene(komut, klasor=None):
        open(k + "/../oyuncu.py", "w").write(OYUNCU + "\nexec(compile(open(sys.argv[1]).read(), sys.argv[1], 'exec'), {'__name__': '__main__'})")
        p = subprocess.run(["timeout", "25", "python", k + "/../oyuncu.py", komut[1]], cwd=k, capture_output=True, text=True); dene.son = p.stdout + p.stderr[-800:] + ("\nOYUN KAPANDI" if "BİTMEDİ" not in p.stdout else "")
        return ("", p.stderr[-1500:]) if "Traceback" in p.stderr else ("tamam", "")
    dene.son = ""; ai.terminalde = dene; t = time.time()
    ai.kod(model, [], ISTEK, k)
    kod_ = open(k + "/main.py").read()
    print(f"===== {model} tur {tur+1}: {time.time()-t:.0f} sn\n{kod_}\n--- oynanış\n{dene.son}", flush=True)
