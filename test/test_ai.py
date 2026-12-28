"""Sahte Ollama sunucusuyla 'ai' programını dener. Çalıştır: python3 test/test_ai.py"""
import http.server, json, os, subprocess, sys, tempfile, threading
AI = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../airootfs/usr/local/bin/ai")
gelen = []

def cevap(eylem, metin, komut=""):
    return {"role": "assistant", "content": json.dumps({"eylem": eylem, "metin": metin, "komut": komut})}
def cagri(k): return cevap("komut", "deneme", k)

class H(http.server.BaseHTTPRequestHandler):
    cevaplar = []
    def log_message(self, *a): pass
    def yaz(self, o):
        self.send_response(200); self.end_headers(); self.wfile.write(json.dumps(o).encode())
    def do_GET(self): self.yaz({"models": [{"name": "huihui_ai/qwen3.5-abliterated:4b"}]})
    def do_POST(self):
        gelen.append(json.loads(self.rfile.read(int(self.headers["Content-Length"]))))
        self.yaz({"message": H.cevaplar.pop(0)})

s = http.server.ThreadingHTTPServer(("127.0.0.1", 0), H)
threading.Thread(target=s.serve_forever, daemon=True).start()

def dene(cevaplar, girdi):
    H.cevaplar = cevaplar + [cevap("cevap", "bitti")]; gelen.clear()
    p = subprocess.run([sys.executable, AI], input=girdi, text=True, capture_output=True, timeout=60,
                       env={**os.environ, "AI_ADRES": f"http://127.0.0.1:{s.server_port}"})
    assert p.returncode == 0, p.stderr
    return p.stdout

d = tempfile.mkdtemp(); f = d + "/x"
yap = lambda: open(f, "w").close()
o = dene([cagri("echo merhaba-$((40+2))")], "selam\ne\nçık\n")
assert "merhaba-42" in o and "merhaba-42" in gelen[-1]["messages"][-1]["content"]
o = dene([cagri(f"touch {f}")], "a\nh\nçık\n"); assert not os.path.exists(f) and "reddetti" in gelen[-1]["messages"][-1]["content"]
yap(); o = dene([cagri(f"rm -rf {f}")], "a\ne\nçık\n"); assert os.path.exists(f) and "DİKKAT" in o   # 'e' yetmez
o = dene([cagri(f"rm -rf {f}")], "a\nEVET\nçık\n"); assert not os.path.exists(f)
o = dene([cagri("echo gizli\r\x1b[2Kls")], "a\nh\nçık\n"); assert "\x1b[2K" not in o and "\\x1b" in o   # gizli karakter
o = dene([{"role": "assistant", "content": "bozuk"}], "a\nçık\n"); assert "anlaşılır" in o
o = dene([cagri("echo bir"), cagri("echo bir")], "a\ne\nçık\n"); assert "az önce" in gelen[-1]["messages"][-1]["content"]
o = dene([cagri("echo x")] , "a\n"); assert not H.cevaplar == []                                      # girdi biterse çalıştırma
print("ai: tüm denemeler geçti")
