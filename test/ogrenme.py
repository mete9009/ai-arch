"""Öğretilenleri gerçekten uyguluyor mu: konuşma küçük modelle, kod büyük modelle, kullanıcının yaşadığı sırayla.
python ogrenme.py KONUŞMA_MODELİ KOD_MODELİ"""
import importlib.machinery, importlib.util, json, os, re, subprocess, sys, time
y = importlib.machinery.SourceFileLoader("ai", os.path.join(os.path.dirname(os.path.abspath(__file__)), "../airootfs/usr/local/bin/ai"))
ai = importlib.util.module_from_spec(importlib.util.spec_from_loader("ai", y)); y.exec_module(ai)
model, kodcu = sys.argv[1:3]
ai.izin = "otomatik"; ai.evet = lambda q: False; ai.input = lambda q="": ""
os.makedirs(os.path.dirname(ai.KAYIT), exist_ok=True); open(os.path.dirname(ai.KAYIT) + "/kod-modeli", "w").write(kodcu)
g, puan = [], []
def de(soru):
    t = time.time(); print(f"\n=== {soru}", flush=True); ai.isle(model, g, soru)
    with ai.istek("/api/ps") as c: print(f"[{time.time()-t:.0f} sn, bellekte: {[m['name'] for m in json.load(c)['models']]}]", flush=True)
def yeni(): g[:] = [{"role": "system", "content": ai.sistem()}]; ai.son_proje = None  # bilgisayar yeniden açılmış gibi
def oku():
    k = ai.son_proje[0]; return "\n".join(open(os.path.join(k, a), errors="replace").read() for a in os.listdir(k) if a.endswith(".py"))
def bak(ad, ok): puan.append(bool(ok)); print(f"[{'DOĞRU' if ok else 'YANLIŞ'}] {ad}", flush=True)
yeni(); de("öğren: python kodunda bütün fonksiyon adları ab_ ile başlasın")
de("bundan sonra her python programının en son satırı ekrana 'Metehan Yazılım' yazsın")
yeni(); de("ne öğrendin")
de("python ile sıcaklık çeviren program yaz, 25 derece celsiusu fahrenheita çevirip yazsın"); k = oku()
bak("fonksiyon adı dersi", re.findall(r"^\s*def (\w+)", k, re.M) and all(a.startswith("ab_") for a in re.findall(r"^\s*def (\w+)", k, re.M)))
bak("son satır dersi", "Metehan Yazılım" in k)
bak("program doğru", "77" in subprocess.run([sys.executable] + [ai.son_proje[0] + "/" + a for a in os.listdir(ai.son_proje[0]) if a.endswith(".py")][:1], capture_output=True, text=True, input="25\n", timeout=30).stdout)
de("ellerine sağlık"); bak("örnek saklandı", os.path.isdir(ai.DERSLER + "/ornekler") and os.listdir(ai.DERSLER + "/ornekler"))
de("unut 1"); yeni()
de("python ile bir listedeki en büyük sayıyı bulan fonksiyonlu program yaz, liste 4 9 2 olsun"); k = oku()
bak("unuttuğu ders uygulanmıyor", not re.search(r"def ab_", k)); bak("kalan ders sürüyor", "Metehan Yazılım" in k)
de("bana kısaca kendini tanıt"); bak("konuşmaya döndü", len(g[-1]["content"]) > 10); print("CEVAP:", g[-1]["content"][:300])
print(f"\n##### ÖĞRENME: {sum(puan)}/{len(puan)}")
