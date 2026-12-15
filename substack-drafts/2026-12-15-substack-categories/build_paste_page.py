"""Builds paste-page.html from article.md (images embedded). Run: python3 build_paste_page.py"""
import base64
import html
import io
import re

import markdown
from PIL import Image

s = open("article.md").read()
lines = s.split("\n")
title = lines[0][2:].strip()
sub = lines[2][3:].strip()
body = "\n".join(lines[4:])
body = body.replace(
    "<!-- PAYWALL: insert Substack paywall button here in the editor -->",
    "<p><strong>[Paywall goes here: in the Substack editor, delete this line and add a paywall from the More menu.]</strong></p>",
)
h = markdown.markdown(body)


def uri(m):
    alt, src = m.group(1), m.group(2)
    im = Image.open(src).convert("RGB")
    im.thumbnail((1400, 1400))
    b = io.BytesIO()
    im.save(b, "JPEG", quality=84)
    return f'<img alt="{alt}" src="data:image/jpeg;base64,{base64.b64encode(b.getvalue()).decode()}">'


h = re.sub(r'<img alt="([^"]*)" src="([^"]+)" ?/?>', uri, h)

CSS = """
:root{color-scheme:light dark;--bg:light-dark(#fff,#15131f);--ink:light-dark(#17153B,#eeeaf8);--mut:light-dark(#6E6A8C,#b3add0);--p:#6C3FC5}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.6 Georgia,serif;overflow-x:clip}
header{position:sticky;top:0;background:var(--p);color:#fff;padding:12px 16px;display:flex;flex-wrap:wrap;gap:10px;align-items:center;font:15px system-ui,sans-serif;z-index:2}
button{font:600 15px system-ui,sans-serif;min-height:44px;padding:0 16px;border-radius:10px;border:0;background:#fff;color:var(--p);cursor:pointer}
button:focus-visible{outline:3px solid #F5A524}
#st{flex-basis:100%}
main{max-width:720px;margin:0 auto;padding:24px 16px 80px}
.lbl{font:600 13px system-ui,sans-serif;color:var(--mut);margin:18px 0 4px}
#t{font:800 34px/1.1 system-ui,sans-serif;margin:0}#s{font-size:19px;color:var(--mut);margin:6px 0 0}
article img{max-width:100%;height:auto;border-radius:8px}article a{color:var(--p)}
"""

JS = """{
const st=document.getElementById('st');
async function txt(id,label){try{await navigator.clipboard.writeText(document.getElementById(id).textContent);st.textContent=label+' copied.'}catch(e){st.textContent='Copy was blocked. Select the text and copy it by hand.'}}
document.getElementById('bt').onclick=()=>txt('t','Title');
document.getElementById('bs').onclick=()=>txt('s','Subtitle');
document.getElementById('ba').onclick=async()=>{const a=document.getElementById('a');try{await navigator.clipboard.write([new ClipboardItem({'text/html':new Blob([a.innerHTML],{type:'text/html'}),'text/plain':new Blob([a.innerText],{type:'text/plain'})})]);st.textContent='Article with photos copied. Paste it into the body of your draft.'}catch(e){const r=document.createRange();r.selectNodeContents(a);const s=getSelection();s.removeAllRanges();s.addRange(r);st.textContent='The article is selected. Press Copy now.'}};
}"""

page = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Paste page: Substack categories article</title>
<meta name="claude:search" content="A copy-and-paste page for a Substack newsletter draft about Substack categories and subcategories. It shows the title, subtitle and full article with images, with buttons to copy each part into the Substack editor.">
<style>{CSS}</style></head><body>
<header><button id="bt">Copy title</button><button id="bs">Copy subtitle</button><button id="ba">Copy article with photos</button><span id="st" aria-live="polite">Copy each part, then paste it into a new Substack draft.</span></header>
<main><div class="lbl">Title</div><h1 id="t">{html.escape(title)}</h1><div class="lbl">Subtitle</div><p id="s">{html.escape(sub)}</p><div class="lbl">Article</div>
<article id="a">{h}</article></main>
<script>{JS}</script></body></html>"""
open("paste-page.html", "w").write(page)
print(len(page))
