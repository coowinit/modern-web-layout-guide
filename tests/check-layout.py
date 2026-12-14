from playwright.sync_api import sync_playwright
from pathlib import Path
import re,base64,json
root=Path(__file__).resolve().parents[1]
html=(root/'presentation/index.html').read_text()
css='\n'.join((root/'assets/css'/name).read_text() for name in ['tokens.css','base.css','components.css','playground.css','presentation.css','visual.css','print.css'])
for asset in (root/'assets/images').glob('*.svg'):
 css=css.replace('../images/'+asset.name,'data:image/svg+xml;base64,'+base64.b64encode(asset.read_bytes()).decode())
html=re.sub(r'<link[^>]+stylesheet[^>]*>', '<style>'+css+'</style>',html)
html=re.sub(r'<script[^>]+src="[^"]+/(presentation|drawer|visual-preview).js"[^>]*>\s*</script>', '',html)
for diagram in (root/'assets/diagrams').glob('*.svg'):
 html=html.replace('../assets/diagrams/'+diagram.name,'data:image/svg+xml;base64,'+base64.b64encode(diagram.read_bytes()).decode())
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=__import__('os').environ.get('CHROMIUM_PATH'),headless=True,args=['--no-sandbox','--disable-dev-shm-usage'],timeout=8000)
 page=b.new_page(viewport={'width':1366,'height':768});page.on('pageerror',lambda e:print('ERROR',e));page.set_content(html,timeout=8000)
 for name in ['presentation.js','drawer.js','visual-preview.js']:page.add_script_tag(content=(root/'assets/js'/name).read_text())
 for w,h in [(1366,650),(1366,768),(1920,900),(375,667)]:
  page.set_viewport_size({'width':w,'height':h})
  for id in [f'p{i:02}' for i in range(1,61)]:
   page.evaluate('(id)=>location.hash=id',id);page.wait_for_timeout(65)
   r=page.evaluate('''()=>{const s=document.querySelector('.slide:not([hidden])'),f=s.children[2].getBoundingClientRect(),c=s.children[1];return {id:s.id,scroll:document.documentElement.scrollHeight-innerHeight,x:document.documentElement.scrollWidth-innerWidth,fallback:document.body.classList.contains('fit-overflow'),over:[...c.querySelectorAll('*')].filter(e=>e.getBoundingClientRect().bottom>f.top+1).map(e=>e.className||e.tagName).slice(0,8),foot:Math.round(f.bottom-s.getBoundingClientRect().bottom)}}''')
   print(w,h,r,flush=True)
   assert r["id"]==id and r["x"]<=1, r
   if w>=901: assert r["scroll"]<=1 and not r["fallback"] and not r["over"] and r["foot"]<=1, r
 b.close()
