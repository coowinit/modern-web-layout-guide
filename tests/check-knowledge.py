from pathlib import Path
from playwright.sync_api import sync_playwright
import os, re, base64
root=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),args=['--no-sandbox','--disable-dev-shm-usage'])
    page=browser.new_page(viewport={'width':1366,'height':768}); errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    def load(name):
        html=(root/name).read_text()
        css='\n'.join((root/'assets/css'/n).read_text() for n in ['tokens.css','base.css','components.css','playground.css','presentation.css','visual.css','print.css'])
        html=re.sub(r'<link[^>]+rel="stylesheet"[^>]*>',lambda m:'<style>'+css+'</style>',html)
        html=re.sub(r'<script src="assets/js/guide-search.js" defer></script>',lambda m:'<script>'+ (root/'assets/js/guide-search.js').read_text()+'</script>',html)
        for d in (root/'assets').rglob('*.svg'):
            uri='data:image/svg+xml;base64,'+base64.b64encode(d.read_bytes()).decode()
            html=html.replace('../assets/'+str(d.relative_to(root/'assets')),uri).replace('assets/'+str(d.relative_to(root/'assets')),uri)
        page.goto("about:blank");page.set_content(html);page.wait_for_timeout(100)
    load('index.html')
    assert page.locator('.gallery-item:visible').count()==60
    page.locator('#guide-search').fill('P42');assert page.locator('.gallery-item:visible').count()>=1;assert page.locator('a[href="presentation/index.html#p42"]').last.is_visible()
    page.locator('#guide-search').fill('zzzz-no-match');assert page.locator('.gallery-item:visible').count()==0
    page.locator('#guide-reset').click();page.locator('#guide-chapter').select_option('7');assert page.locator('.gallery-item:visible').count()==5
    page.locator('#guide-reset').click();assert page.locator('.gallery-item:visible').count()==60
    print('Search, chapter, no result, reset OK')
    load('examples/box-model.html');assert '248px' in page.locator('#result').inner_text();page.locator('#model').select_option('border-box');assert '200px' in page.locator('#result').inner_text()
    load('examples/rtl.html');page.locator('#direction').select_option('rtl');assert page.locator('#demo').get_attribute('dir')=='rtl';assert page.locator('#demo').evaluate('e=>getComputedStyle(e).direction')=='rtl'
    load('examples/cascade.html');print(page.locator('#result').inner_text(),page.locator('#demo').evaluate('e=>[e.clientWidth,getComputedStyle(e).containerType,getComputedStyle(e.firstElementChild).gridTemplateColumns]'));assert len(page.locator('#result').inner_text().split())==2;page.locator('#override').check();assert len(page.locator('#result').inner_text().split())==1;page.locator('#override').uncheck();assert len(page.locator('#result').inner_text().split())==2
    load('examples/multi-instance.html');a,b=page.locator('.wem-demo').all();a.locator('[data-add]').click();assert a.locator('output').inner_text()=='1' and b.locator('output').inner_text()=='0';a.locator('[data-destroy]').click();a.locator('[data-add]').click();b.locator('[data-add]').click();assert a.locator('output').inner_text()=='1' and b.locator('output').inner_text()=='1'
    print('4 runnable examples OK');assert not errors,errors
    browser.close()
