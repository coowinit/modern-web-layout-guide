from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
root = Path(__file__).resolve().parents[1]
class Page(HTMLParser):
    def __init__(self, path):
        super().__init__(); self.ids=[]; self.links=[]; self.feed(path.read_text(encoding='utf-8'))
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if 'id' in a: self.ids.append(a['id'])
        for k in ('href','src'):
            if a.get(k): self.links.append(a[k])
    handle_startendtag=handle_starttag
pages={p:Page(p) for p in root.rglob('*.html')}; count=0
for p,page in pages.items():
    assert len(page.ids)==len(set(page.ids)), p
    for link in page.links:
        u=urlsplit(link)
        if u.scheme or u.netloc: continue
        target=(p.parent/unquote(u.path)).resolve() if u.path else p
        assert target.is_file(), (p,link)
        if u.fragment and target in pages: assert unquote(u.fragment) in pages[target].ids,(p,link)
        count+=1
ids=pages[root/'presentation/index.html'].ids
assert all(f'p{i:02}' in ids and f'detail-p{i:02}' in ids for i in range(1,61))
print(f'{len(pages)} HTML files; {count} local links; 60 slides and details: OK')
