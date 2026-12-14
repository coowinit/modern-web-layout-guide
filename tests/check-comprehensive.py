from pathlib import Path
from playwright.sync_api import sync_playwright
import os
root=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),args=['--no-sandbox','--disable-dev-shm-usage'])
    page=browser.new_page(viewport={'width':1366,'height':768}); errors=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    def load(name):
        page.goto('about:blank'); page.set_content((root/'examples'/name).read_text())
    load('product-component.html'); a,b=page.locator('.mw-product').all()
    for mode in ['loading','empty','error']:
        a.locator(f'[data-mode={mode}]').click(); assert a.locator('.mw-item').count()==0
        assert b.locator('.mw-item').count()==2
    a.locator('[data-mode=selected]').click(); assert a.locator('[aria-pressed=true]').count()==1
    a.locator('[data-mode=disabled]').click(); assert a.locator('[data-product]:disabled').count()==2
    a.locator('[data-mode=ready]').click(); a.locator('[data-init]').click(); a.locator('[data-product=oak]').click(); assert a.locator('[data-product=oak]').get_attribute('aria-pressed')=='true'
    assert b.locator('[aria-pressed=true]').count()==0
    a.locator('[data-destroy]').click(); assert a.locator('[data-mode=empty]').is_disabled(); assert a.locator('.mw-item').count()==2
    a.locator('[data-init]').click(); assert a.locator('[aria-pressed=true]').count()==0
    print('Six states, duplicate init, isolation, destroy and reinit OK')
    load('masonry.html'); gallery=page.locator('#gallery')
    for mode in ['grid','columns','js','lanes']:
        page.locator('#method').select_option(mode); assert gallery.locator('article').count()==9
        if mode=='js': assert gallery.locator('article').first.evaluate('e=>getComputedStyle(e).position')=='absolute' and gallery.evaluate('e=>e.clientHeight')>0
        if mode=='lanes' and not page.evaluate("CSS.supports('display','grid-lanes')"): assert '回退' in page.locator('#support').inner_text()
    print('Four masonry modes and feature fallback OK'); assert not errors,errors
    browser.close()
