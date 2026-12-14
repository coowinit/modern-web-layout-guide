"""Reject empty teaching headings; Python standard library only."""
from html.parser import HTMLParser
from pathlib import Path
class Audit(HTMLParser):
    def __init__(self):
        super().__init__(); self.template=None; self.heading=None; self.in_heading=False; self.body=''; self.errors=[]; self.count=0
    def finish(self):
        if self.heading is not None:
            self.count+=1
            if not self.body.strip(): self.errors.append((self.template,self.heading.strip()))
        self.heading=None;self.body=''
    def handle_starttag(self,tag,attrs):
        if tag=='template': self.template=dict(attrs).get('id','')
        if self.template and self.template.startswith('detail-') and tag=='h3': self.finish(); self.heading=''; self.in_heading=True
    def handle_endtag(self,tag):
        if tag=='h3': self.in_heading=False
        if tag in ('section','template') and self.template and self.template.startswith('detail-'): self.finish()
        if tag=='template':self.template=None
    def handle_data(self,data):
        if self.heading is not None:
            if self.in_heading:self.heading+=data
            else:self.body+=data
p=Audit();p.feed((Path(__file__).resolve().parents[1]/'presentation/index.html').read_text(encoding='utf-8'));assert not p.errors,p.errors;print(f'{p.count} detail headings: nonempty')
