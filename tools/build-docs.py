"""Generate offline HTML from maintained Markdown. pip install mistune>=3,<4"""
from pathlib import Path
import re, html
import mistune
root=Path(__file__).resolve().parents[1]
md=mistune.create_markdown(escape=True,plugins=['table'])
for source in sorted((root/'docs').glob('*.md')):
    text=source.read_text(encoding='utf-8')
    title=next((line[2:] for line in text.splitlines() if line.startswith('# ')),source.stem)
    body=md(text)
    body=re.sub(r'href="([a-zA-Z0-9_-]+)\.md([#"][^"]*)',r'href="\1.html\2',body)
    (source.with_suffix('.html')).write_text(f'''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{html.escape(title)}</title><link rel="stylesheet" href="../assets/css/style.css"><link rel="stylesheet" href="../assets/css/learning.css"></head><body><main class="wrap section learning-doc"><nav><a href="../index.html">首页</a> · <a href="index.html">参考手册</a> · <a href="{source.name}">Markdown 源文档</a></nav>{body}</main></body></html>''',encoding='utf-8')
