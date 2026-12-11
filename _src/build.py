import math, html, re, os, shutil
from data import S, L, PAGE_TITLES
OUT=os.path.dirname(os.path.abspath(__file__))+"/.."
NAVY="#0A1628"; ACC="#1FA8A0"; ICON_STROKE="#192C75"

def icon_svg(s, inline=True, size=None):
    body=s['svg']
    if inline:
        return ('<svg class="rz360-ic" viewBox="0 0 48 48" width="%s" height="%s" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">%s</svg>'%(size or 36,size or 36,body))
    body=body.replace('class="a"','stroke="%s"'%ACC)
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48" width="96" height="96" role="img" aria-labelledby="t"><title id="t">%s</title><g fill="none" stroke="%s" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">%s</g></svg>\n'%(s['name'],ICON_STROKE,body))

for s in S:
    open(f"{OUT}/icons/{s['id']}.svg","w").write(icon_svg(s,False))

CSS=open(os.path.dirname(os.path.abspath(__file__))+"/block.css").read()
CSS=re.sub(r'/\*.*?\*/','',CSS,flags=re.S); CSS=re.sub(r'\s*\n\s*','\n',CSS).strip()

n=len(S)
nodes=[]; cards=[]
for i,s in enumerate(S):
    ang=i*360/n
    href=L[s['link']]
    nodes.append(f'''<li class="rz360-node" style="--a:{ang:.0f}deg"><a href="{href}" data-name="{html.escape(s['name'])}" data-desc="{html.escape(s['desc'])}" aria-describedby="rz360-d{i}"><span class="rz360-node-ic">{icon_svg(s,size=34)}</span><span class="rz360-node-name">{s['name']}</span><span class="rz360-node-tag">{s['tag']}</span></a><span class="rz360-sr" id="rz360-d{i}">{s['desc']}</span></li>''')
    cards.append(f'''<li><a class="rz360-card" href="{href}"><span class="rz360-card-ic">{icon_svg(s,size=32)}</span><span class="rz360-card-txt"><span class="rz360-card-name">{s['name']} <span class="rz360-card-tag">{s['tag']}</span></span><span class="rz360-card-desc">{s['desc']}</span></span></a></li>''')

rays="".join(f'<line x1="300" y1="300" x2="{300+235*math.sin(math.radians(i*360/n)):.1f}" y2="{300-235*math.cos(math.radians(i*360/n)):.1f}"/>' for i in range(n))

CHECK='<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" focusable="false"><circle cx="12" cy="12" r="11" fill="#1FA8A0"/><path d="M7 12.5l3.2 3.2L17 9" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
CROSS='<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" focusable="false"><circle cx="12" cy="12" r="11" fill="#E4E2DA"/><path d="M8.5 8.5l7 7M15.5 8.5l-7 7" fill="none" stroke="#6B6A64" stroke-width="2.2" stroke-linecap="round"/></svg>'
ROWS=[
 ("אנשי קשר","איש קשר נפרד מול כל יועץ","איש קשר אחד לכל התחומים"),
 ("תיאום בין היועצים","על היזם והאדריכל; סתירות בין נספחים מתגלות בבדיקת הוועדה","תיאום פנימי מראש; הסתירות נפתרות אצלנו לפני ההגשה"),
 ("הגשה","נספחים נפרדים שמוגשים בזמנים שונים","הגשה אחת מתואמת לוועדה ולמכון הבקרה"),
 ("הצעת מחיר","כמה הצעות להשוואה, לתיאום ולמעקב","הצעת מחיר משולבת אחת תוך 24 שעות"),
 ("לוח זמנים","כמה לוחות זמנים שתלויים זה בזה","לוח זמנים אחד, מהתב״ע ועד טופס 4"),
 ("הערות ותיקונים","סבבי הערות חוזרים ותיקוני תוכניות","פחות סבבי הערות ופחות תיקוני תוכניות"),
 ("אחריות","אחריות מפוצלת בין משרדים","מומחה חותם בכל תחום, עובד החברה, בלי קבלני משנה"),
]
rows="".join(f'<tr><th scope="row">{a}</th><td class="rz360-sep"><span class="rz360-mk">{CROSS}</span><span><span class="rz360-sr">עם יועצים נפרדים: </span>{b}</span></td><td class="rz360-one"><span class="rz360-mk">{CHECK}</span><span><span class="rz360-sr">עם רזאור 360°: </span>{c}</span></td></tr>' for a,b,c in ROWS)

BEN=[
 ("time","חיסכון בזמן","לוח זמנים אחד והגשה אחת מתואמת. כשהנספחים מתואמים ביניהם מראש, יש פחות סבבי הערות והפרויקט מתקדם להיתר בלי עצירות.",
  '<circle cx="24" cy="26" r="15"/><path d="M24 17v9l6 4"/><path d="M19 5h10M24 5v6"/>'),
 ("money","חיסכון בכסף","הצעת מחיר משולבת אחת במקום כמה הצעות נפרדות. תיאום מוקדם מונע סתירות בין נספחים, ולכן פחות תיקוני תוכניות ופחות שעות עבודה כפולה של צוות התכנון.",
  '<rect x="6" y="13" width="36" height="24" rx="4"/><circle cx="24" cy="25" r="5"/><path d="M12 19v0M36 31v0" stroke-width="3"/>'),
 ("risk","פחות סיכונים","נספחים מבוססים ומדידות מוסמכות שנבנים לעמוד בבדיקת הוועדה, מכון הבקרה והמשרד להגנת הסביבה, ומענה מקצועי להתנגדויות ולעררים.",
  '<path d="M24 5l16 6v12c0 10-7 17-16 20C15 40 8 33 8 23V11z"/><path d="M17 24l5 5 9-10"/>'),
 ("calm","שקט ליזם","איש קשר אחד לכל התחומים, משלב התב״ע ועד טופס 4. אנחנו מתאמים, אתם מתקדמים.",
  '<circle cx="24" cy="15" r="7"/><path d="M10 41c1-8 7-13 14-13s13 5 14 13"/><path d="M34 6l3 3 6-6"/>'),
]
ben="".join(f'<li class="rz360-ben"><span class="rz360-ben-ic"><svg viewBox="0 0 48 48" width="30" height="30" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">{p}</svg></span><h3>{t}</h3><p>{d}</p></li>' for k,t,d,p in BEN)

STEPS=[("תב״ע","נספח סביבתי, אקוסטי, קרינה ונגר"),("תיק מידע","קריאת התנאים ותיאום מוקדם עם הרשויות"),("בקרת תכן והיתר","חיזוי, חישובים, ת״י 5281 ופתרונות מיגון"),("ביצוע","פיקוח עליון ובדיקות ביניים"),("טופס 4","מדידות סיום ודוח אחד לכל התחומים")]
steps="".join(f'<li><span class="rz360-step-n" aria-hidden="true">{i+1}</span><span class="rz360-step-t">{t}</span><span class="rz360-step-d">{d}</span></li>' for i,(t,d) in enumerate(STEPS))

JS='''(function(){var r=document.querySelectorAll('.rz360');r.forEach(function(root){var hub=root.querySelector('.rz360-hub-live');if(!hub)return;var def=hub.innerHTML;var ns=root.querySelectorAll('.rz360-node a');function show(a){hub.innerHTML='<span class="rz360-hub-name"></span><span class="rz360-hub-desc"></span>';hub.firstChild.textContent=a.getAttribute('data-name');hub.lastChild.textContent=a.getAttribute('data-desc');root.querySelector('.rz360-wheel').classList.add('is-active');}function reset(){hub.innerHTML=def;root.querySelector('.rz360-wheel').classList.remove('is-active');}ns.forEach(function(a){a.addEventListener('mouseenter',function(){show(a)});a.addEventListener('focus',function(){show(a)});a.addEventListener('mouseleave',reset);a.addEventListener('blur',reset);});if(window.matchMedia&&!window.matchMedia('(prefers-reduced-motion: reduce)').matches&&'IntersectionObserver' in window){root.classList.add('rz360-anim');var io=new IntersectionObserver(function(e){e.forEach(function(x){if(x.isIntersecting){x.target.classList.add('is-in');io.unobserve(x.target);}})},{threshold:.15});root.querySelectorAll('.rz360-reveal').forEach(function(el){io.observe(el)});}});})();'''

LOGO="https://www.razore.co.il/wp-content/uploads/2023/05/logo-clear-02-300x203.png"
BLOCK=f'''<!-- RAZORE 360 BLOCK v1 | להדבקה ב-Elementor HTML widget | CSS ממוקם תחת .rz360 | ללא תלויות חיצוניות -->
<section class="rz360" dir="rtl" lang="he" aria-labelledby="rz360-title">
<style>{CSS}</style>
<div class="rz360-hero">
 <div class="rz360-bg" aria-hidden="true"></div>
 <div class="rz360-wrap rz360-hero-grid">
  <div class="rz360-intro rz360-reveal">
   <p class="rz360-eyebrow"><span class="rz360-dot" aria-hidden="true"></span>מעטפת ייעוץ ותכנון 360° · קבוצת רזאור · ויטל הררי</p>
   <h2 id="rz360-title" class="rz360-h">כל הייעוצים לפרויקט <span class="rz360-hl">תחת קורת גג אחת</span></h2>
   <p class="rz360-lead">בנייה ירוקה, תרמי ואנרגיה, מיקרו־אקלים, אקוסטיקה, קרינה, הידרולוגיה וסביבה: כל היועצים הסביבתיים של הפרויקט בצוות אחד, עם איש קשר אחד, לוח זמנים אחד והגשה אחת מתואמת. משלב התב״ע ועד טופס 4.</p>
   <ul class="rz360-stats" aria-label="הקבוצה במספרים, לפי פרופיל החברה 2026">
    <li><b>36</b><span>שירותים</span></li>
    <li><b>7</b><span>מחלקות מקצועיות</span></li>
    <li><b>120</b><span>מהנדסים, יועצים ואנשי מקצוע</span></li>
   </ul>
   <p class="rz360-src">הנתונים מתוך פרופיל החברה 2026.</p>
   <div class="rz360-ctas">
    <a class="rz360-btn rz360-btn-p" href="{L['contact']}">הצעת מחיר משולבת תוך 24 שעות<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" focusable="false"><path d="M15 6l-6 6 6 6" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></a>
    <a class="rz360-btn rz360-btn-g" href="tel:036022210" aria-label="התקשרו למוקד השירות: 03-6022210"><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" focusable="false"><path d="M6.6 3h3l1.6 4.4-2 1.4a12 12 0 0 0 6 6l1.4-2 4.4 1.6v3a2 2 0 0 1-2.2 2A17.5 17.5 0 0 1 4.6 5.2 2 2 0 0 1 6.6 3z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/></svg><bdi>03-6022210</bdi></a>
   </div>
  </div>
  <div class="rz360-wheel-col rz360-reveal">
   <div class="rz360-wheel">
    <svg class="rz360-orbit" viewBox="0 0 600 600" aria-hidden="true" focusable="false">
     <defs><radialGradient id="rz360-glow" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#1FA8A0" stop-opacity=".35"/><stop offset="1" stop-color="#1FA8A0" stop-opacity="0"/></radialGradient></defs>
     <circle cx="300" cy="300" r="290" fill="url(#rz360-glow)"/>
     <g class="rz360-rays" stroke="#3FC1B8" stroke-opacity=".28" stroke-width="1">{rays}</g>
     <circle cx="300" cy="300" r="235" fill="none" stroke="#3FC1B8" stroke-opacity=".45" stroke-width="1.5"/>
     <g class="rz360-spin"><circle cx="300" cy="300" r="270" fill="none" stroke="#C8F04A" stroke-opacity=".55" stroke-width="2" stroke-dasharray="3 14" stroke-linecap="round"/><circle cx="300" cy="30" r="5" fill="#C8F04A"/></g>
     <circle cx="300" cy="300" r="150" fill="none" stroke="#fff" stroke-opacity=".12" stroke-width="1"/>
    </svg>
    <div class="rz360-hub">
     <img src="{LOGO}" width="150" height="101" alt="רזאור הנדסה וייעוץ" loading="lazy" decoding="async">
     <div class="rz360-hub-live" aria-hidden="true"><span class="rz360-hub-360">360°</span><span class="rz360-hub-desc">{n} תחומי ייעוץ. צוות אחד.</span></div>
    </div>
    <ul class="rz360-nodes" aria-label="תחומי הייעוץ של רזאור 360°">{''.join(nodes)}</ul>
   </div>
  </div>
 </div>
 <div class="rz360-wrap rz360-cards-wrap">
  <h3 class="rz360-cards-h">כל תחומי הייעוץ</h3>
  <ul class="rz360-cards" aria-label="תחומי הייעוץ של רזאור 360°">{''.join(cards)}</ul>
 </div>
</div>
<div class="rz360-light">
 <div class="rz360-wrap">
  <h3 class="rz360-h3 rz360-reveal">מה יוצא ליזם מזה</h3>
  <ul class="rz360-bens rz360-reveal">{ben}</ul>
  <div class="rz360-cmp rz360-reveal">
   <table>
    <caption><span class="rz360-h3">יועצים נפרדים או מעטפת אחת?</span><span class="rz360-cap-sub">השוואה איכותית של אופן העבודה בפרויקט</span></caption>
    <thead><tr><th scope="col"><span class="rz360-sr">נושא</span></th><th scope="col" class="rz360-sep-h">עם יועצים נפרדים</th><th scope="col" class="rz360-one-h">עם רזאור 360°</th></tr></thead>
    <tbody>{rows}</tbody>
   </table>
  </div>
  <div class="rz360-steps-box rz360-reveal">
   <h3 class="rz360-h3">מלווים אתכם בכל שלב</h3>
   <ol class="rz360-steps">{steps}</ol>
  </div>
 </div>
</div>
<div class="rz360-cta">
 <div class="rz360-wrap rz360-cta-in">
  <div><p class="rz360-cta-t">יש לכם פרויקט? שלחו תוכניות ונחזור עם הצעת מחיר משולבת תוך 24 שעות.</p><p class="rz360-cta-s">ביצוע מקצועי בידי מהנדסים מומחים, בפיקוח ובהובלה של ד״ר לירן רז.</p></div>
  <div class="rz360-ctas">
   <a class="rz360-btn rz360-btn-d" href="{L['contact']}">לקבלת הצעת מחיר משולבת</a>
   <a class="rz360-btn rz360-btn-o" href="tel:036022210" aria-label="התקשרו למוקד השירות: 03-6022210"><bdi>03-6022210</bdi></a>
  </div>
 </div>
</div>
<script>{JS}</script>
</section>
<!-- /RAZORE 360 BLOCK -->
'''
BLOCK=BLOCK.replace('360°','&lrm;360°&lrm;').replace('&lrm;360°&lrm;</span><span class="rz360-hub-desc">','360°</span><span class="rz360-hub-desc">')
open(f"{OUT}/block.html","w").write(BLOCK)

PREV=open(os.path.dirname(os.path.abspath(__file__))+"/preview_tpl.html").read().replace("{{BLOCK}}",BLOCK)
nav=["ראשי","איכות סביבה","בנייה ירוקה","ייעוץ קרינה","ייעוץ אקוסטיקה","ייעוץ תרמי","ייעוץ הידרולוגי","פרויקטים נבחרים","אודות","צור קשר"]
open(f"{OUT}/index.html","w").write(PREV)
# link map
lm="| # | תחום | אייקון | דף שירות באתר | קישור |\n|---|---|---|---|---|\n"+"".join(f"| {i+1} | {s['name']} ({s['tag']}) | `icons/{s['id']}.svg` | {PAGE_TITLES[s['link']]} | {L[s['link']]} |\n" for i,s in enumerate(S))
open(f"{OUT}/_src/linkmap.md","w").write(lm)
print("built", len(BLOCK))
