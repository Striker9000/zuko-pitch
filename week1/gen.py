import json, html, pathlib
D = pathlib.Path(__file__).parent
posts = json.load(open(D / 'posts.json', encoding='utf-8'))

def card(p):
    tags = ''.join(f'<span class="pill">{html.escape(t)}</span>' for t in p['where'])
    cap = html.escape(p['caption']).replace('\n', '<br>')
    collab = f'<p class="meta">Collab with <b>@afterdark_lasvegas</b> (accept the invite and it shows on your page too)</p>' if p.get('collab') else ''
    return f'''<article class="post">
  <video src="{p['file']}.mp4" poster="{p['file']}.jpg" controls playsinline preload="none"></video>
  <div class="info">
    <div class="when">{html.escape(p['when'])}</div>
    <h3>{html.escape(p['title'])}</h3>
    <div>{tags}</div>
    <p class="meta">Song: <b>{html.escape(p['song'])}</b></p>
    {collab}
    <p class="cap">{cap}</p>
  </div>
</article>'''

page = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>Afrobeats After Dark | This week's posts</title>
<link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@700&family=Montserrat:wght@500;700;800&display=swap" rel="stylesheet">
<style>
:root{{color-scheme:dark;--ink:#0A0A0A;--panel:#141210;--line:rgba(200,162,75,.32);--gold:#C8A24B;--foil:#E4C680;--ember:#D9481E;--text:#F3F1EC;--mute:#B4ADA0}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--ink);color:var(--text);font:16px/1.55 Montserrat,system-ui,sans-serif;font-weight:500}}
.wrap{{max-width:1100px;margin:0 auto;padding:clamp(24px,5vw,56px) max(4vw,14px)}}
.kicker{{font-size:13px;letter-spacing:.3em;text-transform:uppercase;color:var(--gold);font-weight:800}}
h1{{font-family:Cinzel,serif;font-size:clamp(32px,5vw,56px);margin:8px 0 10px;background:linear-gradient(180deg,#fff1b8,#E4C680 40%,#8a6a22 62%,#E4C680 85%);-webkit-background-clip:text;background-clip:text;color:transparent;line-height:1.1}}
.lead{{color:var(--mute);max-width:62ch;margin:0 0 8px}}
.note{{border:1px solid var(--line);border-left:4px solid var(--ember);background:var(--panel);border-radius:8px;padding:14px 16px;margin:22px 0 8px;max-width:70ch}}
.post{{display:grid;grid-template-columns:minmax(0,300px) 1fr;gap:clamp(16px,3vw,32px);padding:28px 0;border-bottom:1px solid var(--line);align-items:start}}
video{{width:100%;aspect-ratio:9/16;border-radius:10px;background:#111;box-shadow:0 14px 34px rgba(0,0,0,.55)}}
.when{{display:inline-block;background:var(--ember);color:#fff;font-weight:800;font-size:13px;letter-spacing:.08em;padding:5px 10px;border-radius:5px}}
h3{{font-family:Cinzel,serif;color:var(--foil);font-size:24px;margin:12px 0 8px}}
.pill{{display:inline-block;border:1px solid var(--line);color:var(--gold);font-size:12px;font-weight:700;letter-spacing:.08em;padding:3px 9px;border-radius:999px;margin:0 6px 6px 0}}
.meta{{color:var(--mute);margin:8px 0}} .meta b{{color:var(--text)}}
.cap{{background:var(--panel);border:1px solid rgba(255,255,255,.08);border-radius:8px;padding:12px 14px;margin-top:12px}}
footer{{color:var(--mute);font-size:14px;padding-top:24px}}
@media (max-width:640px){{.post{{grid-template-columns:1fr}} video{{max-width:340px}}}}
</style></head><body><div class="wrap">
<div class="kicker">Afrobeats After Dark &middot; Week of Dec 15</div>
<h1>This week's posts</h1>
<p class="lead">Every video here was cut from last weekend's footage. Each one is scheduled on @djzuko_ with the song from the night laid over it. Times are Las Vegas time.</p>
<div class="note"><b>Quick check for you:</b> if anyone in these clips shouldn't be posted, or you want a caption changed, tell DJ Zuko before the post time and it gets swapped. The two flyers come to you as collab invites; accept them and they post on your page too.</div>
{''.join(card(p) for p in posts)}
<footer>The preview players here use the room sound from the night. On Instagram the posts carry the song listed under each one.</footer>
</div></body></html>'''
(D / 'index.html').write_text(page, encoding='utf-8')
print('ok', len(posts))
