from pathlib import Path
from playwright.sync_api import sync_playwright
import os
root=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'),args=['--no-sandbox','--disable-dev-shm-usage'])
    page=browser.new_page(viewport={'width':1366,'height':768}); errors=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    def load(name):
        page.goto('about:blank');page.set_content((root/name).read_text())
    load('docs/self-check.html');assert page.locator('details').count()==20
    page.locator('summary').first.click();assert page.locator('details[open]').count()==1
    load('examples/grid-study.html');page.locator('summary').click()
    assert '0px' in page.locator('#result').inner_text().split('；')[1].split('（')[0].split()
    page.locator('#mode').select_option('auto-fill');assert '0px' not in page.locator('#result').inner_text().split('；')[1].split('（')[0].split()
    load('examples/responsive-strategies.html');page.locator('#width').fill('300');assert len(page.locator('.stack-demo').evaluate('e=>getComputedStyle(e).gridTemplateColumns').split())==1
    page.locator('#width').fill('700');assert len(page.locator('.stack-demo').evaluate('e=>getComputedStyle(e).gridTemplateColumns').split())==2
    load('examples/product-component.html');a,b=page.locator('.mw-product').all();assert a.locator('[data-product=oak]').count()==1 and b.locator('[data-product=teak]').count()==1
    a.locator('summary').click(); field=a.locator('[data-json]');original=field.input_value()
    field.fill('{');a.locator('[data-import]').click();assert 'JSON 无效' in a.locator('[data-feedback]').inner_text()
    a.locator('[data-mode=ready]').click();assert a.locator('.mw-item').count()==0
    field.fill('[]');a.locator('[data-import]').click();assert '暂无' in a.locator('[data-feedback]').inner_text()
    field.fill(original);a.locator('[data-import]').click();a.locator('[data-toggle-item]').click();assert a.locator('[data-product]:disabled').count()==1 and b.locator('[data-product]:disabled').count()==0
    a.locator('[data-destroy]').click();assert field.is_disabled();a.locator('[data-init]').click();assert not field.is_disabled()
    assert not errors, errors;print('20 self-checks, grid tracks, responsive stacking, independent JSON, invalid/empty recovery, item disable and lifecycle OK')
    browser.close()
