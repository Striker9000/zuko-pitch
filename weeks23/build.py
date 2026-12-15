import json, html, pathlib
D = pathlib.Path(__file__).parent
L2 = "Afrobeats, amapiano, dancehall, R&B and hip hop all night. The best Afrobeats and R&B spot in Las Vegas."
L3 = "21+ | RSVP 702-769-7264"
def cap(first, tags): return f"{first}\n{L2}\n{L3}\n{tags}"
HOLD = "Hold until the promoter confirms the night is on"
posts = [
 dict(wk=2, when="TUE DEC 22 · 12:00 PM", file="SHORT_S2_RedSilk", title="The Belly Dancer Shut It Down", song="Ty's pick",
      caption=cap("The belly dancer shut it down. Afrobeats After Dark, every Fri & Sat, 12AM to 4AM.", "#afrobeats #bellydance #vegasnightlife #lasvegas #djzuko_")),
 dict(wk=2, when="WED DEC 23 · 12:00 PM", file="SHORT_S3_Floor", title="2AM in Vegas Hits Different", song="DOD (Sped Up), JT, clean version",
      caption=cap("2AM in Vegas hits different. Come see for yourself this weekend at Afrobeats After Dark.", "#afrobeats #amapiano #lasvegasnightlife #vegasnightlife #djzuko_")),
 dict(wk=2, when="THU DEC 24 · 12:00 PM", file="SHORT_S7_Ladies", title="The Ladies Came to Party", song="Inferno, Peruzzi, Zlatan and Shoday",
      caption=cap("The ladies came to party. Bring your girls Fri & Sat, 12AM to 4AM at Afrobeats After Dark.", "#afrobeats #girlsnightout #vegasnightlife #lasvegasdj #djzuko_")),
 dict(wk=2, when="FRI DEC 25 · 12:00 PM", file="FLYER_F1_Friday", title="Friday Flyer", collab=True, hold=HOLD,
      caption=cap("Friday night in Vegas. Afrobeats After Dark, 12AM to 4AM, and I'm on the decks all night.", "#afrobeats #rnb #lasvegasnightlife #vegasnightlife #djzuko_")),
 dict(wk=2, when="SAT DEC 26 · 12:00 PM", file="FLYER_F2_Saturday", title="Saturday Flyer", collab=True, hold=HOLD,
      caption=cap("Saturday night in Vegas. Afrobeats After Dark, 12AM to 4AM, and I'm on the decks all night.", "#afrobeats #amapiano #dancehall #lasvegas #djzuko_")),
 dict(wk=3, when="TUE DEC 29 · 12:00 PM", file="SHORT_S4_Hookah", title="The Hookah Section Wouldn't Sit Down",
      caption=cap("The hookah section wouldn't sit down. Afrobeats After Dark, every Fri & Sat till 4AM.", "#afrobeats #hookahlounge #dancehall #vegasnightlife #djzuko_")),
 dict(wk=3, when="WED DEC 30 · 12:00 PM", file="SHORT_S5_Birthday", title="Birthday Table Energy",
      caption=cap("Birthday table energy. Celebrating soon? Bring the whole section to Afrobeats After Dark.", "#vegasbirthday #afrobeats #rnb #lasvegasnightlife #djzuko_")),
 dict(wk=3, when="FRI JAN 1 · 12:00 PM", file="FLYER_F1_Friday", title="Friday Flyer", collab=True, hold=HOLD,
      caption=cap("First Friday of the year in Vegas. Afrobeats After Dark, 12AM to 4AM, and I'm on the decks all night.", "#afrobeats #rnb #lasvegasnightlife #vegasnightlife #djzuko_")),
 dict(wk=3, when="SAT JAN 2 · 12:00 PM", file="FLYER_F2_Saturday", title="Saturday Flyer", collab=True, hold=HOLD,
      caption=cap("First Saturday of the year in Vegas. Afrobeats After Dark, 12AM to 4AM, and I'm on the decks all night.", "#afrobeats #amapiano #dancehall #lasvegas #djzuko_")),
]
json.dump(posts, open(D/'posts.json','w',encoding='utf-8'), ensure_ascii=False, indent=1)

def card(p):
    kind = 'Flyer, stays on the grid' if p['file'].startswith('FLYER') else 'Reel, off the main grid after 3 days'
    pills = ''.join(f'<span class="pill">{t}</span>' for t in [kind, 'Facebook (Only Me)', 'YouTube Short'])
    hold = f'<p class="hold">{html.escape(p["hold"])}</p>' if p.get('hold') else ''
    collab = '<p class="meta">Collab with <b>@afterdark_lasvegas</b></p>' if p.get('collab') else ''
    c = html.escape(p['caption']).replace('\n','<br>')
    return f'''<article class="post"><video src="{p['file']}.mp4" poster="{p['file']}.jpg" controls playsinline preload="none"></video>
<div class="info"><div class="when">{html.escape(p['when'])}</div><h3>{html.escape(p['title'])}</h3><div>{pills}</div>{hold}{collab}
<p class="meta">Song: <b>{html.escape(p.get('song', "picked in Instagram when it's scheduled"), quote=False)}</b></p><p class="cap">{c}</p></div></article>'''

stories = [("Mon Dec 21","Week 1 recap"),("Tue Dec 22","Wings"),("Wed Dec 23","Booth"),("Thu Dec 24","Birthday section"),
           ("Fri Dec 25","Friday flyer (if the night is on)"),("Sat Dec 26","Saturday flyer (if on)"),("Sun Dec 27","Belly dancer"),
           ("Mon Dec 28","2AM floor"),("Tue Dec 29","Ladies"),("Wed Dec 30","Wings"),("Thu Dec 31","Week 1 recap"),
           ("Fri Jan 1","Friday flyer (if on)"),("Sat Jan 2","Saturday flyer (if on)"),("Sun Jan 3","Hookah section")]
srows = ''.join(f'<tr><td>{d}</td><td>{s}</td></tr>' for d,s in stories)
css = (D.parent/'week1'/'index.html').read_text(encoding='utf-8').split('<style>')[1].split('</style>')[0]
extra = ".hold{color:#fff;background:#5a1d0c;border:1px solid var(--ember);border-radius:6px;padding:6px 10px;display:inline-block;font-weight:700;margin:8px 0}h2{font-family:Cinzel,serif;color:var(--foil);margin:40px 0 0}table{border-collapse:collapse;margin-top:12px}td{border-bottom:1px solid var(--line);padding:8px 14px 8px 0}"
def section(wk, label): return f'<h2>{label}</h2>' + ''.join(card(p) for p in posts if p['wk']==wk)
page = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow"><title>Afrobeats After Dark | Weeks 2 and 3</title>
<link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@700&family=Montserrat:wght@500;700;800&display=swap" rel="stylesheet">
<style>{css}{extra}</style></head><body><div class="wrap">
<div class="kicker">Afrobeats After Dark &middot; Dec 21 to Jan 3</div><h1>Weeks 2 and 3</h1>
<p class="lead">Five clips from the same night that haven't posted yet, plus the Friday and Saturday flyers each weekend. One reel a day Tuesday to Thursday, flyers Friday and Saturday. Reels come off the main grid after 3 days so the grid stays flyers. Times are Las Vegas time.</p>
<div class="note"><b>Before anything posts:</b> the Fridays this run are Christmas Day and New Year's Day. Each flyer posts only after the promoter confirms After Dark is on that weekend, and DJ Zuko approves every post before it's scheduled.</div>
{section(2,'Week 2 &middot; Dec 21 to 27')}{section(3,'Week 3 &middot; Dec 28 to Jan 3')}
<h2>Daily Story (doesn't touch the grid)</h2><p class="lead">One Story a day re-sharing a clip that already posted, so the week 1 videos keep running without new grid posts.</p>
<table>{srows}</table>
<footer>Every reel and flyer also goes up as a YouTube Short on Fire Nation Radio at the same time.</footer>
</div></body></html>'''
(D/'index.html').write_text(page, encoding='utf-8'); print('ok', len(posts))
