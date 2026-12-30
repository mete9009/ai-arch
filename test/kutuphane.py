"""Temiz Arch'ta: paket adları gerçek mi, eksik kütüphane inip program açılıyor mu, PyPI yolu çalışıyor mu."""
import importlib.machinery, importlib.util, os, subprocess
y = importlib.machinery.SourceFileLoader("ai", os.path.join(os.path.dirname(os.path.abspath(__file__)), "../airootfs/usr/local/bin/ai"))
ai = importlib.util.module_from_spec(importlib.util.spec_from_loader("ai", y)); y.exec_module(ai)
ai.izin = "otomatik"; ai.evet = lambda q: True
yok = [p for p in sorted({*ai.PAKET.values(), *(ai.paket_adi(m) for m in "requests numpy pandas matplotlib pygame openpyxl flask psutil rich colorama".split())})
       if subprocess.run(["pacman", "-Si", p], capture_output=True).returncode]
print("DEPODA OLMAYAN ADLAR:", yok or "hiç")
def proje(ad, kod):
    k = "/tmp/" + ad; os.makedirs(k, exist_ok=True); open(k + "/main.py", "w").write(kod); return k
k = proje("pencere", "import tkinter as tk\nfrom PIL import Image\np = tk.Tk(); tk.Label(p, text='selam').pack(); p.after(500, p.destroy); p.mainloop(); print('pencere acildi')")
assert set(ai.eksik_kutuphaneler(k)) == {"tkinter", "PIL"}, ai.eksik_kutuphaneler(k)
assert ai.kutuphane_kur(k) == []
o = subprocess.run(["xvfb-run", "-a", ai.python_yolu(), "main.py"], cwd=k, capture_output=True, text=True); print(o.stdout, o.stderr); assert "pencere acildi" in o.stdout
assert ai.kutuphane_kur(k) == []
k = proje("pypi", "import pyfiglet\nprint(pyfiglet.figlet_format('ai'))")
print("pyfiglet Arch adı depoda:", subprocess.run(["pacman", "-Si", "python-pyfiglet"], capture_output=True).returncode == 0)
k = proje("pypi2", "import customtkinter\nprint('ozel tk')")
assert ai.kutuphane_kur(k) == [], "PyPI"
o = ai.terminalde([ai.python_yolu(), "main.py"], k); assert not o[1], o
print("kütüphane: tüm denemeler geçti")
