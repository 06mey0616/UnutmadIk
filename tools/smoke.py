# Sayfayı tarayıcıda açar, JS hatası ve anasayfa sayaçlarını yazdırır. Beklenen: [] ve üç sayı.
import os
from playwright.sync_api import sync_playwright
p_ = 'file://' + os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'index.html'))
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(); er = []
    pg.on('pageerror', lambda e: er.append(str(e)))
    pg.goto(p_); pg.wait_for_timeout(1500)
    print(er, pg.evaluate("[document.getElementById('nCan')?.textContent,document.getElementById('nOlay')?.textContent,document.getElementById('nDiger')?.textContent]"))
