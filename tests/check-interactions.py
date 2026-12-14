from pathlib import Path
from playwright.sync_api import sync_playwright
import re,base64
root=Path(__file__).resolve().parents[1]
css='\n'.join((root/'assets/css'/n).read_text() for n in ['tokens.css','base.css','components.css','playground.css','presentation.css','visual.css','print.css'])
for asset in (root/'assets/images').glob('*.svg'):
 css=css.replace('../images/'+asset.name,'data:image/svg+xml;base64,'+base64.b64encode(asset.read_bytes()).decode())
def load(page,name,scripts):
 h=(root/name).read_text();h=re.sub(r'<link\b[^>]*rel="stylesheet"[^>]*>',lambda m:'<style>'+css+'</style>',h);h=re.sub(r'<script\b[^>]*src="[^"]+"[^>]*>\s*</script>','',h)
 for d in (root/'assets/diagrams').glob('*.svg'):h=h.replace('../assets/diagrams/'+d.name,'data:image/svg+xml;base64,'+base64.b64encode(d.read_bytes()).decode())
 h=h.replace('../assets/images/architecture.svg','data:image/svg+xml;base64,'+base64.b64encode((root/'assets/images/architecture.svg').read_bytes()).decode())
 page.set_content(h)
 for s in scripts:page.add_script_tag(content=(root/'assets/js'/s).read_text())
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=__import__('os').environ.get('CHROMIUM_PATH'),args=['--no-sandbox','--disable-dev-shm-usage']);page=b.new_page(viewport={'width':1920,'height':900});errs=[];page.on('pageerror',lambda e:errs.append(str(e)))
 load(page,'presentation/index.html',['presentation.js','drawer.js','visual-preview.js']);page.evaluate("location.hash='p42'");page.wait_for_timeout(120)
 for w in [220,419,420,421,650,220]:
  page.locator('[data-responsive] input').fill(str(w));page.wait_for_timeout(80)
  r=page.locator('[data-responsive]').evaluate('''e=>({width:e.querySelector('.preview').getBoundingClientRect().width,cols:getComputedStyle(e.querySelector('.product')).gridTemplateColumns,status:e.querySelector('[data-status]').textContent,scroll:document.documentElement.scrollHeight-innerHeight})''');print('P42',w,r);assert len(r['cols'].split())==(2 if r['width']>=420 else 1);assert ('双列' in r['status'])==(r['width']>=420);assert r['scroll']<=1
 page.locator('#toc-open').click();assert page.locator('#toc a[aria-current=page]').count()==1;page.locator('#toc details').filter(has=page.locator('a[href="#p08"]')).locator('summary').click();page.locator('#toc a[href="#p08"]').click();page.wait_for_timeout(100);assert 'P08' in page.locator('#counter').inner_text()
 for w in [220,650]:
  page.locator('#compare-range').fill(str(w));page.wait_for_timeout(80);print('P08',w,page.locator('#compare-status').inner_text());assert page.locator('.fixed-grid').evaluate('e=>getComputedStyle(e).gridTemplateColumns.split(" ").length')==3
 page.locator('#detail-open').click();assert page.locator('#detail').evaluate('e=>e.open');page.keyboard.press('Escape');assert not page.locator('#detail').evaluate('e=>e.open');page.locator('#next').click();assert 'P09' in page.locator('#counter').inner_text();page.locator('#prev').click();assert 'P08' in page.locator('#counter').inner_text();print('nav/detail OK')
 page.evaluate("location.hash='p22'");page.wait_for_timeout(100)
 for button in page.locator('#p22 button[data-color]').all():
  color=button.get_attribute('data-color');name=button.get_attribute('data-name');button.click();assert page.locator('#p22 .config-deck').get_attribute('fill')==color;assert page.locator('#p22 .config-name').inner_text()==name;assert page.locator('#p22 button[aria-pressed=true]').count()==1
 print('P22 all swatches OK')
 page.evaluate("location.hash='p13'");page.wait_for_timeout(100)
 sizes=page.locator('#p13 .masonry-demo .case-scene').evaluate_all('(els)=>els.map(e=>[e.clientWidth,e.clientHeight])');assert len(set(x[0] for x in sizes))<=2 and len(set(x[1] for x in sizes))>=4;print('P13 masonry',sizes)
 for id in ['p13','p22','p31','p33','p35','p40','p57']:
  page.evaluate('(id)=>location.hash=id',id);page.wait_for_timeout(100)
  page.locator('#visual-zoom').click();assert page.locator('#visual-dialog').evaluate('e=>e.open');assert page.locator('#visual-dialog-body > *').count()==1
  page.keyboard.press('Escape');assert not page.locator('#visual-dialog').evaluate('e=>e.open');print('Zoom',id,'OK')
 page=b.new_page(viewport={'width':1440,'height':900});page.on('pageerror',lambda e:errs.append(str(e)));load(page,'playground/index.html',['playground.js','experiments.js'])
 for w in [220,419,420,421,900]:
  page.locator('#width').fill(str(w));page.wait_for_timeout(70);r=page.locator('#container').evaluate('''e=>({width:e.getBoundingClientRect().width,cols:getComputedStyle(e.querySelector('.product')).gridTemplateColumns})''');print('Lab04',w,r,page.locator('#container-status').inner_text());assert len(r['cols'].split())==(2 if r['width']>=420 else 1)
 page.select_option('#cols','4');assert page.locator('#preview').evaluate('e=>getComputedStyle(e).gridTemplateColumns.split(" ").length')==4;page.locator('#gap').fill('32');page.locator('#radius').fill('24');page.select_option('#ratio','1/1');assert page.locator('#preview').evaluate('e=>getComputedStyle(e).gap')=='32px';page.locator('#reset').click();assert page.locator('#cols').input_value()=='3';print('Lab01 OK',errs);assert not errs
 for n,key,val,prop,expected in [(2,"direction","column","flexDirection","column"),(3,"span","3","gridColumnStart","span 3"),(6,"fit","contain","objectFit","contain")]:
  lab=page.locator(f'[data-lab="{n}"]'); lab.locator(f'[data-key="{key}"]').select_option(val); target=lab.locator(".x-target > :first-child" if n==3 else ".x-target"); assert target.evaluate("(e,p)=>getComputedStyle(e)[p]",prop)==expected; lab.locator("button[type=reset]").click(); print("Lab",n,"OK")
 for n,key,val,var,expected in [(5,"width","800","width",None),(7,"gap","24","--space","24px"),(8,"position","80","--position","80%")]:
  lab=page.locator(f'[data-lab="{n}"]'); lab.locator(f'[data-key="{key}"]').fill(val); target=lab.locator(".x-target"); assert target.evaluate("(e,p)=>e.style.getPropertyValue(p)",var)==(expected or "800px"); lab.locator("button[type=reset]").click(); print("Lab",n,"OK")
 assert not errs; b.close()
