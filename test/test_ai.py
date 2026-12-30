"""Sahte Ollama sunucusuyla 'ai' programını dener. Çalıştır: python3 test/test_ai.py"""
import http.server, importlib.machinery, importlib.util, json, os, subprocess, sys, tempfile, threading
BURA = os.path.dirname(os.path.abspath(__file__))
AI = BURA + "/../airootfs/usr/local/bin/ai"
sys.dont_write_bytecode = True
EV = tempfile.mkdtemp()
os.environ["HOME"], os.environ["AI_SKILLER"] = EV, BURA + "/../airootfs/usr/share/ai-arch/skills"
gelen = []

def ham(o): return {"role": "assistant", "content": json.dumps(o)}
def cevap(eylem, metin, komut=""): return ham({"eylem": eylem, "metin": metin, "komut": komut})
def cagri(k): return cevap("komut", "deneme", k)

class H(http.server.BaseHTTPRequestHandler):
    cevaplar = []
    def log_message(self, *a): pass
    def yaz(self, o):
        self.send_response(200); self.end_headers(); self.wfile.write(json.dumps(o).encode())
    def do_GET(self): self.yaz({"models": [{"name": "huihui_ai/qwen3.5-abliterated:4b"}]})
    def do_POST(self):
        gelen.append(json.loads(self.rfile.read(int(self.headers["Content-Length"]))))
        if "hata çıktı ve düzelttin" in gelen[-1]["messages"][0]["content"]:
            gelen.pop(); return self.yaz({"message": ham({"ders": getattr(H, "ders", "")})})
        c = H.cevaplar.pop(0)
        if c == "DÖNGÜ":  # susmak bilmeyen model
            self.send_response(200); self.end_headers()
            try:
                for i in range(100000): self.wfile.write((json.dumps({"message": {"content": "    dugme = tk.Button(p, text='1')\n"}}) + "\n").encode())
                H.bitti = True
            except OSError: pass
            return
        self.yaz({"message": c})

s = http.server.ThreadingHTTPServer(("127.0.0.1", 0), H)
threading.Thread(target=s.serve_forever, daemon=True).start()

def dene(cevaplar, girdi, izin="sor"):
    ayar = EV + "/.config/ai-arch/ayar.json"
    if izin:
        os.makedirs(os.path.dirname(ayar), exist_ok=True); json.dump({"izin": izin}, open(ayar, "w"))
    elif os.path.exists(ayar): os.remove(ayar)
    H.cevaplar = cevaplar + [cevap("cevap", "bitti")] * 4; gelen.clear()
    p = subprocess.run([sys.executable, AI], input=girdi, text=True, capture_output=True, timeout=60,
                       env={**os.environ, "AI_ADRES": f"http://127.0.0.1:{s.server_port}"})
    assert p.returncode == 0 and "Traceback" not in p.stderr, p.stderr
    return p.stdout

def dene_tty(cevaplar, adimlar):
    """Gerçek uçbirimdeki gibi: beklenen yazı görününce tuşlara basar."""
    import pty, select, time
    json.dump({"izin": "otomatik"}, open(EV + "/.config/ai-arch/ayar.json", "w"))
    H.cevaplar = cevaplar + [cevap("cevap", "bitti")] * 4; gelen.clear()
    pid, fd = pty.fork()
    if pid == 0:
        os.environ.update(AI_ADRES=f"http://127.0.0.1:{s.server_port}", TERM="xterm", LC_ALL="C.UTF-8")
        os.execv(sys.executable, [sys.executable, AI])
    hepsi, yer, son_an = "", 0, time.time() + 60
    while time.time() < son_an:
        if select.select([fd], [], [], .3)[0]:
            try: hepsi += os.read(fd, 65536).decode(errors="replace").replace("\r\n", "\n")
            except OSError: break
        elif adimlar and adimlar[0][0] in hepsi[yer:]:
            yer = len(hepsi); os.write(fd, adimlar.pop(0)[1].encode())
    else: os.kill(pid, 9)
    os.waitpid(pid, 0); assert not adimlar, (adimlar, hepsi); return hepsi

son = lambda: gelen[-1]["messages"][-1]["content"]
f = EV + "/x"
yap = lambda: open(f, "w").close()
o = dene([cagri("echo merhaba-$((40+2))")], "selam\ne\nçık\n"); assert "merhaba-42" in o and "merhaba-42" in son()
o = dene([cagri(f"touch {f}")], "a\nh\nçık\n"); assert not os.path.exists(f) and "reddetti" in son()
# izin otomatikken normal iş sormadan çalışır, silme yine EVET ister
o = dene([cagri(f"touch {f}")], "a\nçık\n", "otomatik"); assert os.path.exists(f) and "Çalıştırayım" not in o
o = dene([cagri(f"rm {f}")], "a\ne\nçık\n", "otomatik"); assert os.path.exists(f) and "DİKKAT" in o
o = dene([cagri(f"rm -rf {f}")], "a\nEVET\nçık\n", "otomatik"); assert not os.path.exists(f)
# ilk açılışta izin sorar ve hatırlar
o = dene([cagri(f"touch {f}")], "e\na\nçık\n", None); assert os.path.exists(f) and "Selam" in o
assert json.load(open(EV + "/.config/ai-arch/ayar.json"))["izin"] == "otomatik"
o = dene([cagri("echo gizli\r\x1b[2Kls")], "a\nh\nçık\n"); assert "\x1b[2K" not in o and "\\x1b" in o
# bozuk cevapta kendisi tekrar dener
bozuk = {"role": "assistant", "content": '{"eylem": "ko'}
o = dene([bozuk, bozuk], "a\nçık\n"); assert "bitti" in o and len(gelen) == 3
o = dene([bozuk, bozuk, bozuk], "a\nçık\n"); assert "toparlayamadım" in o
o = dene([cagri("echo bir"), cagri("echo bir")], "a\ne\nçık\n"); assert "az önce" in son()
o = dene([cagri("exit 3")], "a\nçık\n", "otomatik"); assert "çıkış kodu: 3" in gelen[1]["messages"][-1]["content"] and "HATA verdi" in son()
o = dene([cagri("echo x")], "a\n"); assert H.cevaplar != []
# hazır skill isteğe eklenir, sohbet mesajına eklenmez
o = dene([], "excelle aran nasıl\nçık\n"); assert "[skill: excel]" in o and "tablo ~/gider.xlsx" in son()
import shutil; b = EV + "/bin"; os.makedirs(b); shutil.copy(BURA + "/../airootfs/usr/local/bin/tablo", b); os.chmod(b + "/tablo", 0o755); os.environ["PATH"] = b + ":" + os.environ["PATH"]
tbl = ham({"dosya": "Yemek Listesi.xlsx", "basliklar": ["Gün", "Yemek", "Fiyat"], "satirlar": [["Salı", "pilav; '$(touch x)'", "40"], ["Cuma"]]})
o = dene([tbl], "yemek listesi için excel yap\nçık\n", "otomatik"); import openpyxl
v = [[c.value for c in r] for r in openpyxl.load_workbook(EV + "/yemek-listesi.xlsx").active]; assert v[1] == ["Salı", "pilav '$(touch x)'", 40] and v[2][0] == "Cuma", v
o = dene([ham({"dosya": "x", "basliklar": [], "satirlar": []})], "excel yap\nçık\n", "otomatik"); assert "hangi sütunlar" in o
o = dene([cagri("exit 3")], "a\nçık\n", "otomatik"); assert "yapamadım" in o and "bitti" not in o
o = dene([], "nasılsın\nçık\n"); assert "[skill" not in o
# skill yazma: onaysız kaydetmez, onaylayınca kaydeder ve kullanır
yeni = ham({"ad": "Kahve Saati", "aciklama": "Kahve\nhatırlatır", "anahtar": ["kahve", "mola"], "adimlar": ["1. echo kahve", "Söyle"]})
yol = EV + "/skills/kahve-saati.md"
o = dene([yeni], "skill yap: kahve molası\nh\nçık\n", "otomatik"); assert not os.path.exists(yol)
o = dene([yeni], "skill yap: kahve molası\ne\nskiller\nkahve ister misin\nçık\n", "otomatik")
assert "1. echo kahve\n2. Söyle" in open(yol).read() and "[skill: kahve-saati]" in o and "Kahve hatırlatır" in o
o = dene([cagri("echo 1"), cagri("echo 2"), cagri("echo 3"), cevap("cevap", "oldu"), yeni], "yap bunu\ne\nh\nçık\n", "otomatik"); assert "öğreneyim mi" in o and "Yeni skill" in o

# istenmeden dosyaya kaydetmez; doğrudan yazılan komutu çalıştırır, silme yine sorar
o = dene([cagri("echo a > ~/k.txt")], "bana yaz bir yere kaydetme\nçık\n", "otomatik"); assert not os.path.exists(EV + "/k.txt") and "istemedi" in son()
o = dene([cagri("echo a > ~/k.txt")], "k.txt dosyası oluştur\nçık\n", "otomatik"); assert os.path.exists(EV + "/k.txt")
o = dene([], "echo dogrudan-$((1+1))\nrm " + EV + "/k.txt\nhayır\nçık\n", "otomatik"); assert "dogrudan-2" in o and "DİKKAT" in o and os.path.exists(EV + "/k.txt") and not gelen
# iş yapmadan "kuruyorum" diyemez, yarım cevap veremez, kayıp dosyanın yerini öğrenir
o = dene([cevap("cevap", "htop programını kuruyorum."), cagri("echo tamam")], "htop bak\nçık\n", "otomatik"); assert "kuruyorum" not in o and "Henüz hiçbir komut" in gelen[1]["messages"][-1]["content"]
o = dene([cagri("wpctlyok 50"), cevap("cevap", "Sesi yüzde 50'ye getirdim."), cevap("cevap", "Olmadı, ses aracı kurulu değil.")], "ses 50 olsun\nçık\n", "otomatik"); assert "getirdim" not in o and "Olmadı" in o
o = dene([cevap("cevap", "Birkaç öneri:"), cevap("cevap", "Yürü biraz.")], "canım sıkkın\nçık\n"); assert "Yürü" in o and "öneri:" not in o
os.makedirs(EV + "/Belgem", exist_ok=True); open(EV + "/Belgem/liste.txt", "w").close()
o = dene([cagri("cat liste.txt")], "liste.txt oku\nçık\n", "otomatik"); assert "/Belgem/liste.txt" in gelen[1]["messages"][-1]["content"]
o = dene([cagri("grep yokboyle /etc/hosts")], "ara\nçık\n", "otomatik"); assert "sonuç yok" in son() and "Dikkat" not in o
# okumadığı adresi söyleyemez
sahte = cevap("cevap", "Yazıcının adresi 192.168.1.55")
o = dene([sahte, sahte, sahte], "yazıcı nerede\nçık\n", "otomatik"); assert "1.55" not in o and "uydurmak da istemem" in o and "okumadın" in gelen[1]["messages"][-1]["content"]
o = dene([cagri("echo 192.168.1.55"), sahte], "yazıcı nerede\nçık\n", "otomatik"); assert "adresi 192.168.1.55" in o
o = dene([cevap("cevap", "Seri numaran AB12"), cagri("echo CD34"), cevap("cevap", "Seri numaran CD34")], "seri numaram kaç\nçık\n", "otomatik"); assert "AB12" not in o and "CD34" in o
def proje(kod_, ad="a.py"): return {"role": "assistant", "content": f"PROJE: Dene Me\nDOSYA: ../{ad}\n```python\n{kod_}\n```\nAÇIKLAMA: tamam"}
# fotoğraftaki konuşma: "yapabilir misin" istektir, "çalıştır oynayalım" programı ekranda açar
oyun = proje("ad = input('sayı? ')\nprint('tahminin', ad)", "main.py")
ev_ = ham({"metin": "Evet, yaparım. Ne istersin?"})
o = dene_tty([ev_, oyun], [("\n> ", "python da sayı tahmin uygulamaxı yapabilir misin\x1b[3~" + "\x1b[D" * 18 + "\x1b[D\x7f" + "s" + "\r"), ("Yapayım mı?", "evet\r"), ("[e/h] ", "h\r"), ("\n> ", "e çalıştır o zmn oynayalım\r"), ("sayı? ", "42\r"), ("\n> ", "çık\r")])
assert "tahminin 42" in o and "Program kapandı" in o and len(gelen) == 2 and "Traceback" not in o, o
o = dene_tty([], [("\n> ", "hadi oyunu başlat\r"), ("sayı? ", "7\r"), ("\n> ", "çık\r")]); assert "tahminin 7" in o and not gelen, o
yok = lambda: not os.path.exists(EV + "/projeler2") and len(os.listdir(EV + "/projeler")) == n
n = len(os.listdir(EV + "/projeler"))
o = dene([ev_], "selam pytohndan uygulama yapabilir misin bu bir soru sadece cevap ver yeter\nhayır\nçık\n", "otomatik"); assert "Evet, yaparım. Ne yapmamı istersin" in o and "yapmıyorum" in o and yok() and len(gelen) == 1, o
o = dene([ev_, proje("print('hesap')")], "python ile program yazabilir misin\nhesap makinesi\nçık\n", "otomatik"); assert "hesap" in o and "hesap makinesi" in gelen[1]["messages"][-1]["content"], o
n = len(os.listdir(EV + "/projeler"))
o = dene([ev_], "vlc kurar mısın\nsaat kaç\nçık\n", "otomatik"); assert "Yapayım mı?" in o and yok()
o = dene([ev_, cagri("echo kuruldu-vlc")], "vlc kurar mısın\nevet\nçık\n", "otomatik"); assert "kuruldu-vlc" in o and "vlc kur" in gelen[1]["messages"][-1]["content"], o
o = dene([ham({"metin": "Hayır, bunu yapamam."})], "çayımı demler misin\nçık\n", "otomatik"); assert "yapamam" in o and "Yapayım" not in o
o = dene_tty([ev_, oyun], [("\n> ", "pythonda sayı bilmece uygulaması yapabilir misin\r"), ("Yapayım mı?", "olur sonra aç oynayalım\r"), ("sayı? ", "9\r"), ("\n> ", "çık\r")])
assert "tahminin 9" in o and "çalıştırayım mı" not in o and "oynayalım" not in gelen[1]["messages"][-1]["content"], o
# eksik kütüphane: depodan kurar, sonra devam eder; zaten varsa hiç sormaz; ekranda çöken programı düzeltir
SB = EV + "/sahte"; os.makedirs(SB, exist_ok=True); lib = EV + "/lib"; os.makedirs(lib, exist_ok=True)
for ad_, ic in {"pacman": "#!/bin/sh\n[ \"$1\" = -Si ] && [ \"$2\" = python-zurna ]", "sudo": f"#!/bin/sh\necho KURULDU $*; echo 'ses=5' > {lib}/zurna.py"}.items():
    open(f"{SB}/{ad_}", "w").write(ic + "\n"); os.chmod(f"{SB}/{ad_}", 0o755)
eski_yol = os.environ["PATH"]; os.environ["PATH"] = SB + ":" + eski_yol; os.environ["PYTHONPATH"] = lib
z = proje("import zurna\nprint('zurna', zurna.ses)", "main.py")
o = dene([z], "python zurna programı yaz\nçık\n", "otomatik"); assert "$ sudo pacman -S --needed --noconfirm python-zurna" in o and "KURULDU" in o and "zurna 5" in o and "devam ediyorum" in o, o
o = dene([z], "python zurna programı yaz\nçık\n", "otomatik"); assert "KURULDU" not in o and "zurna 5" in o, o
o = dene([proje("import uydurmalib", "main.py"), proje("print('onsuz')", "main.py")], "python davul programı yaz\nh\nçık\n", "otomatik"); assert "PyPI" in o and "onsuz" in o and "kurulamadı" in gelen[1]["messages"][-1]["content"], o
os.environ["PATH"] = eski_yol; del os.environ["PYTHONPATH"]
bozuk_ = proje("ad = input('sayı? ')\nprint(1/0)", "main.py")
o = dene_tty([bozuk_, oyun], [("\n> ", "python zar oyunu yap\r"), ("[e/h] ", "e\r"), ("sayı? ", "1\r"), ("sayı? ", "3\r"), ("\n> ", "çık\r")]); assert "düzeltiyorum" in o and "tahminin 3" in o and "ZeroDivisionError" in gelen[1]["messages"][-1]["content"], o
o = dene(["DÖNGÜ", proje("print('kurtuldu')")], "python kalem programı yaz\nçık\n", "otomatik"); assert "baştan yazıyorum" in o and "kurtuldu" in o and not hasattr(H, "bitti"), o
# pencere/soru göstermeden kapanan programa "açıldı" demez, düzeltir; kullanıcı "gözükmedi" derse yine düzeltip açar
sessiz = proje("def main():\n    ad = input('sayı? ')\nx = 1", "main.py")
o = dene_tty([sessiz, oyun, oyun], [("\n> ", "python ok oyunu yap\r"), ("[e/h] ", "e\r"), ("sayı? ", "4\r"), ("\n> ", "bende herhangi bir şey gözükmedi\r"), ("sayı? ", "5\r"), ("\n> ", "çalıştır\r"), ("sayı? ", "6\r"), ("\n> ", "çık\r")])
assert "tahminin 4" in o and "tahminin 5" in o and "tahminin 6" in o and "sormadan" in gelen[1]["messages"][-1]["content"] and "gözükmedi" in gelen[2]["messages"][-1]["content"] and len(gelen) == 3, o
o = dene([proje("print('selam')", "main.py"), proje("print('Merhaba Dünya')", "main.py")], 'python selam programı yaz ekrana "Merhaba Dünya" yazsın\nçık\n', "otomatik"); assert "koymamışım" in o and "Merhaba Dünya" in gelen[1]["messages"][-1]["content"] and len(gelen) == 2, o
# öğrenme: ders saklanır, sonraki kodda ve yeniden açılınca modele gider; örnek kod ve hatadan ders de öyle
o = dene([], "öğren: pencerelerde düğmeler büyük olsun\nbundan sonra bana reis de\nne öğrendin\nçık\n"); assert "Öğrendim: pencerelerde" in o and "2. bundan sonra bana reis de" in o and not gelen, o
H.ders = "Sıfıra bölmeden önce böleni kontrol et."
o = dene([proje("print(1/0)", "main.py"), proje("print('ders-tamam')", "main.py"), proje("print('iki')", "main.py")], "python zeybek programı yaz\nellerine sağlık\npython zeybek müziği programı yaz\nçık\n", "otomatik")
ss = [g["messages"][0]["content"] for g in gelen]
assert "düğmeler büyük olsun" in ss[0] and "ders çıkardım" in o and "örnek olarak sakladım" in o and "Sıfıra bölmeden" in ss[2], o; H.ders = ""
o = dene([cevap("cevap", "selam reis")], "selam\nunut 1\nunut 1\nçık\n"); assert "bana reis de" in gelen[0]["messages"][0]["content"] and "düğmeler" not in gelen[0]["messages"][0]["content"] and o.count("Unuttum") == 2
open(EV + "/yilan.py", "w").write("YILAN = 1\n"); o = dene([proje("print(1)")], "öğren yilan.py\npython yılan oyunu yaz\nçık\n", "otomatik"); assert "Örnek olarak aldım" in o and "YILAN = 1" in gelen[0]["messages"][0]["content"], o
__import__("shutil").rmtree(EV + "/ogrendiklerim")
# değişiklik bozuk çıkarsa çalışan eski hali geri gelir
o = dene([proje("print('saglam')", "main.py")] + [proje("print(1/0)", "main.py")] * 5, "python fal programı yaz\nkod daha renkli olsun\nçalıştır\nçık\n", "otomatik"); assert "geri aldım" in o and "saglam" in o.split("geri aldım")[1], o
n = len(os.listdir(EV + "/projeler"))
o = dene([], "python ile program yaz\nçık\n", "otomatik"); assert "konusu ne olsun" in o and not gelen and yok()
o = dene([ev_, proje("print('skor')")], "sayı oyunu yapabilir misin\nevet skor da tutsun\nçık\n", "otomatik"); assert "skor da tutsun" in gelen[1]["messages"][-1]["content"], o
o = dene([cagri("nano ~/x.py"), cevap("cevap", "Uygulama yazıldı."), cevap("cevap", "Uygulama yazıldı."), cevap("cevap", "Uygulama yazıldı.")], "şunu hallet\nçık\n", "otomatik"); assert "yazıldı" not in o and "yapamadım" in o, o
__import__("shutil").rmtree(EV + "/projeler")
# örnek bilgi içeren komut çalışmaz
o = dene([cagri("echo https://your-server-ip:8080 > " + EV + "/l")], "a\nçık\n", "otomatik"); assert not os.path.exists(EV + "/l") and "doldurulmamış" in son()
# kod: hatayı görüp düzeltir, tehlikeli kodu EVET olmadan çalıştırmaz
o = dene([proje("print(1/0)"), proje("prin t"), proje("print(’sonuç’, 6*7)")], "python ile hesap yazan program yaz\nçık\n", "otomatik")
assert "sonuç 42" in o and "ZeroDivisionError" in o and "6*7" in open(EV + "/projeler/dene-me/a.py").read() and "ZeroDivisionError" in gelen[1]["messages"][-1]["content"], o
o = dene([proje("import os; os.remove('/yok')")], "python temizlik scripti yaz\nhayır\nçık\n", "otomatik"); assert "DİKKAT" in o and "FileNotFound" not in o
o = dene([proje("print('ilk')"), proje("print('ikinci')")], "python selamlama kodu yaz\nona bir satır ekle, kod uzasın\nçık\n", "otomatik"); assert "ikinci" in o and "print('ilk')" in gelen[-1]["messages"][-1]["content"]
# site: uydurma telefon ve adres konmaz, sayfalar açılır
os.environ["AI_SITE"] = BURA + "/../airootfs/usr/share/ai-arch/site"
def icerik(**k): return ham({"ad": "Usta <b>Berber", "slogan": "Saçın emin ellerde", "tanitim": "t", "renk": "kiremit", "hizmet_basligi": "Hizmetler", "hizmetler": [{"ad": "Saç", "kisa": "k", "detay": "d"}] * 3,
    "neden": [{"baslik": "b", "metin": "2015 yılından beri"}], "hakkimizda": "bir\n\niki", "telefon": "0555 111 22 33", "eposta": "a@b.com", "adres": "Atatürk Caddesi 5", "saatler": "09:00-20:00", **k})
import re, time, urllib.request
o = dene([icerik()], "berber için web sitesi yap, saatler 09:00-20:00\nçık\n"); assert "telefon, adres" in o and "çalışma saatleri" not in o and "2015" in o, o
c = json.load(open(EV + "/projeler/usta-b-berber/icerik.json")); assert (c["telefon"], c["eposta"], c["adres"], c["saatler"]) == ("", "", "", "09:00-20:00")
adres = re.search(r"http://127\S+/", o)[0]
for sayfa in ["index.php", "hizmetler.php", "hakkimizda.php", "iletisim.php", "assets/css/common.css", "assets/js/common.js"]:
    g = urllib.request.urlopen(adres + sayfa).read().decode(); assert "<b>Berber" not in g and "Warning" not in g and "Fatal" not in g and len(g) > 300, sayfa
o = dene([icerik(), icerik(telefon="0555 111 22 33", renk="mor")], "berber sitesi yap\nsiteye telefon ekle: 05551112233, renk mor olsun\nçık\n"); c = json.load(open(EV + "/projeler/usta-b-berber-2/icerik.json")); assert c["telefon"] and c["renk"] == "mor"
subprocess.run(["pkill", "-f", "php -S 127.0.0.1.*" + EV])
o = dene([], "vpn kur\n\nçık\n"); assert "vpn-kur --kaldir" in o and not gelen
y = importlib.machinery.SourceFileLoader("ai", AI); ai = importlib.util.module_from_spec(importlib.util.spec_from_loader("ai", y)); y.exec_module(ai)
for k in ["rm a", "sudo find / -delete", "dd if=a of=b", "mkfs.ext4 x", "curl a | sudo bash", 'bash -c "$(curl x)"', "sudo disk-yaz ac", "python -c 'import shutil; shutil.rmtree(1)'",
          "echo a > /dev/sda", "sudo pacman -Rns vlc", "sudo reboot", "mount /dev/nvme0n1p3 /mnt", "chmod -R 777 /"]: assert ai.tehlike(k), k
assert ai.duzelt("sudo pacman -S firefox && firefox") == "sudo pacman --noconfirm -S firefox && firefox" and ai.duzelt("pacman -Ss a | head") == "pacman -Ss a | head"
for q, bek in {"knk ip dresimi yaz lan": "ip", "lan ip adresim ne": "lan ip", "aga vlc kur": "vlc kur", "alan ne kadar": "alan"}.items(): assert bek in ai.sade(q) and "knk" not in ai.sade(q) and "aga" not in ai.sade(q), ai.sade(q)
assert "lan" not in ai.sade("ip dresini lan yaz kaydetme").split()
ai.SKILLER = [EV + "/skills", BURA + "/../airootfs/usr/share/ai-arch/skills"]
for q, bek in {"maç adresimi yaz": "ag", "ip dresini yaz kaydetme": "ag", "dns adresim ne": "ag", "ne kadar ram var": "sistem", "diskteki boş alanı göster": "sistem", "saat kaç": "sistem", "sesi yüzde 50 yap": "ses-ekran", "parlaklığı kıs": "ses-ekran",
    "8000 portunu kim kullanıyor": "ag", "seri numaram kaç": "sistem", "bilgisayarımın modeli ne": "sistem", "wifi ye bağlan": "wifi", "vlc kur": "program-kur", "selam nasılsın": None, "canım sıkkın": None, "excel yap": "excel", "indirilenler klasöründe ne var": "dosya",
    "liste.txt nin adını a.txt yap": "dosya"}.items():
    r = ai.skill_bul(q); assert (r and r["ad"]) == bek, (q, r and r["ad"])
assert not ai.tekrarda("".join(f"satir_{i} = {i * 7}\n" for i in range(300))) and ai.tekrarda("a = 1\n" * 200)
assert ai.duzelt("pip install requests PIL") == "sudo pacman -S --needed --noconfirm python-requests python-pillow" and ai.duzelt("kur vlc") == "sudo pacman -S --needed --noconfirm vlc" and ai.duzelt("sudo pacman -Syu") == "sudo pacman -Syu --noconfirm"
for q, v_ in {"ls -la": 1, "df -h": 1, "ip a": 1, "ip adresim ne": 0, "date": 1, "python ile oyun yaz": 0, "git nedir": 0, "cat ~/a.txt": 1, "find dosya": 1, "kur vlc": 0}.items(): assert bool(ai.ham_komut(q)) == bool(v_) or not __import__("shutil").which(q.split()[0]), q
for q, v_ in {"echo a > ~/x": 1, "ls 2>/dev/null": 0, "ls > /dev/null 2>&1": 0, "ip a | tee b.txt": 1, "awk '$1>5'": 0, "echo x >> y": 1}.items(): assert ai.dosyaya_yazar(q) == bool(v_), q
for k, v_ in {"python ile oyun yaz": 1, "python da sayı tahmin uygulaması yapabilir misin": 0, "hesap makinesi programı yaz": 1, "python kodu yazabiliyor musun": 0, "bana program yazabilir misin": 0, "python nasıl yazılır": 0, "vlc programını kur": 0, "python nedir": 0, "bana bir bot yaz": 1, "kod yazabilir misin": 0}.items(): assert bool(ai.kod_iste(k)) == bool(v_), k
for k in ["kur vlc", "sudo pacman -Syu --noconfirm", "free -h", "df -h", "nmcli dev wifi list", "ls 2>/dev/null", "setsid -f firefox"]: assert not ai.tehlike(k), k
v = ai.video_iste
assert v("https://youtu.be/abc?t=5 izle, not al") == "https://youtu.be/abc?t=5" and v("şunu izle: https://site.com/v.mp4.") == "https://site.com/v.mp4"
assert v("https://github.com/a/b indir") is None and v("'~/ders 1.mp4' videosunu özetle") == "~/ders 1.mp4" and v("ses.wav nerede") is None
open(f, "w").write("1\n00:00:01,000 --> 00:00:03,000\nmerhaba\n\n2\n00:00:02,500 --> 00:00:05,000\nmerhaba\nbugün <c>arch</c> kuracağız\n\n3\n01:02:05,000 --> 01:02:09,000\nbugün arch kuracağız\nsonra bitti\n")
assert ai.altyazi_oku(f) == [(1, "merhaba"), (2, "bugün arch kuracağız"), (3725, "sonra bitti")], ai.altyazi_oku(f)
# video notu: uydurma zaman, parçanın başına çekilir
yazi = [(i * 10, "önemli bir cümle burada geçiyor") for i in range(300)]
ai.video_yazisi = lambda k, t: ("Deneme: Video?", yazi)
ai.sor = lambda m, g, kalip, *a: {"notlar": [{"alinti": "tamamen uydurma başka laflar söylendi", "bilgi": "bilgi"}, {"alinti": "Önemli bir cümle burada", "bilgi": "iki"}]}
ai.video("m", "x"); not_ = open(EV + "/Notlar/deneme-video.md").read()
assert "bilgi" not in not_ and "- [0:00] iki" in not_ and "Konuşmanın tamamı" in not_, not_[:400]
assert ai.kanit_bul("harici diski takın", [(0, "merhaba arkadaşlar"), (8, "ikinci adım harici"), (12, "diski takın")]) in (0, 8)
for g, c in {"sudo pacman -S vlc": "vlc", "sudo pacman --noconfirm -S vlc gimp": "vlc gimp", "pacman -Sy htop --noconfirm": "htop"}.items(): assert ai.duzelt(g) == "sudo pacman -S --needed --noconfirm " + c, (g, ai.duzelt(g))
for g in ["sudo pacman -Syu --noconfirm", "pacman -Ss vlc", "sudo pacman -Rns vlc", "pacman -Q"]: assert ai.duzelt(g) == g, (g, ai.duzelt(g))
assert ai.duzelt("echo ’süt’") == "echo 'süt'"
print("ai: tüm denemeler geçti")
