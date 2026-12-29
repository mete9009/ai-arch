"""Yapılan siteleri telefon ve masaüstü boyunda açıp taşma, hata ve hero yüksekliğine bakar."""
import glob, os, subprocess, sys, time
from playwright.sync_api import sync_playwright
hata = 0
with sync_playwright() as p:
    b = p.chromium.launch()
    for i, d in enumerate(sorted(os.path.dirname(x) for x in glob.glob(sys.argv[1] + "/*/icerik.json"))):
        s = subprocess.Popen(["php", "-S", f"127.0.0.1:{8100+i}", "-t", d], stderr=subprocess.DEVNULL); time.sleep(1)
        for ad, w, h in (("telefon", 390, 844), ("masaustu", 1440, 900)):
            for sayfa in ("index", "hizmetler", "hakkimizda", "iletisim"):
                pg = b.new_page(viewport={"width": w, "height": h}); kotu = []
                pg.on("pageerror", lambda e: kotu.append(str(e))); pg.on("response", lambda r: r.status >= 400 and kotu.append(r.url))
                r = pg.goto(f"http://127.0.0.1:{8100+i}/{sayfa}.php"); pg.wait_for_timeout(500)
                if pg.evaluate("document.documentElement.scrollWidth > innerWidth"): kotu.append("yatay taşma")
                if sayfa == "index" and pg.evaluate("document.querySelector('.giris').offsetHeight / innerHeight") < .9: kotu.append("hero kısa")
                pg.screenshot(path=f"{sys.argv[1]}/{os.path.basename(d)}-{sayfa}-{ad}-ust.png")
                pg.evaluate("document.querySelectorAll('.gel').forEach(e => e.classList.add('geldi'))"); pg.wait_for_timeout(900)
                pg.screenshot(path=f"{sys.argv[1]}/{os.path.basename(d)}-{sayfa}-{ad}.png", full_page=True)
                print(os.path.basename(d), sayfa, ad, kotu or "temiz"); hata += len(kotu); pg.close()
        s.terminate()
sys.exit(hata > 0)
