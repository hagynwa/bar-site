"""Build deck.html: the presentation of "עוד קצת ילדות" for the yishuv's CEO.

Run:  python3 06-ceo-deck/build_deck.py
The page is a right-to-left slide deck drawn on a fixed 1920x1080 stage that scales to the window.
It is published as an Artifact together with the files in media/ (the publisher adds <html>/<body>).
"""
import json
import os
import random
import re

HERE = os.path.dirname(os.path.abspath(__file__))
PARTS = os.path.join(HERE, "..", "brand", "logo", "parts")
L = json.load(open(os.path.join(PARTS, "layout.json")))


def inner(name):
    """The drawing inside one of the logo's layer files (they share one 655x369 frame)."""
    s = open(os.path.join(PARTS, name), encoding="utf-8").read()
    return re.search(r"<svg[^>]*>(.*)</svg>", s, flags=re.S).group(1)


def logo(cls=""):
    """The stacked logo as layers, so the cover can raise the sun and write the words."""
    import math
    cx, cy, r = L["sun"]
    rays = "".join(
        f'<line class="ray" style="--i:{i}" x1="{cx + math.cos(math.radians(a)) * L["rays"]["r0"]:.1f}" y1="{cy + math.sin(math.radians(a)) * L["rays"]["r0"]:.1f}" '
        f'x2="{cx + math.cos(math.radians(a)) * L["rays"]["r1"]:.1f}" y2="{cy + math.sin(math.radians(a)) * L["rays"]["r1"]:.1f}" stroke="#FECC0C" stroke-width="7" stroke-linecap="round"/>'
        for i, a in enumerate(L["rays"]["angles"]))
    base = L["iy"] + L["hillBase"] * L["scale"]
    return (f'<svg class="logo {cls}" viewBox="0 0 655 369" role="img" aria-label="עוד קצת ילדות">'
            f'<defs><clipPath id="sky{cls}"><rect x="0" y="-60" width="655" height="{base + 60:.1f}"/></clipPath></defs>'
            f'<g clip-path="url(#sky{cls})"><g class="sunrise"><g transform="translate({L["ix"]:.2f} {L["iy"]:.2f}) scale({L["scale"]})">{rays}</g>{inner("sun.svg")}</g></g>'
            f'<g class="hills">{inner("hills.svg")}</g><g class="words">{inner("words.svg")}</g></svg>')


def mark(size=64):
    return (f'<svg width="{size}" height="{size * 110 // 160}" viewBox="0 0 160 110" aria-hidden="true"><g stroke="#FECC0C" stroke-width="7" stroke-linecap="round">'
            '<line x1="80" y1="22" x2="80" y2="10"/><line x1="54" y1="30" x2="47" y2="21"/><line x1="106" y1="30" x2="113" y2="21"/><line x1="38" y1="52" x2="27" y2="49"/><line x1="122" y1="52" x2="133" y2="49"/></g>'
            '<circle cx="80" cy="66" r="34" fill="#FECC0C"/><path d="M2 104 Q40 62 78 78 Q110 90 134 104 Z" fill="#699F03"/><path d="M60 104 Q100 76 158 104 Z" fill="#B5D96E"/></svg>')


def stamp(text, cls=""):
    return f'<span class="stamp {cls}">{text}</span>'


def src(text):
    return f'<p class="src">{text}</p>'


def en(text):
    return f'<span dir="ltr">{text}</span>'


SLIDES = {}
KEYS = ["cover", "gate", "sleep", "class", "lecture", "journey", "teasers", "hall", "pact", "purchase", "channels", "guerrilla", "research", "result", "open", "budget", "ask"]


def slide(body, cls="", key=None):
    """Keep a slide under a key; the page is assembled later in ORDER, which also numbers the slides."""
    key = key or KEYS[len([k for k in SLIDES if k in KEYS])]
    SLIDES[key] = (body, cls)


# ------------------------------------------------------------------ 1 · cover
slide(f'''
<div class="cover-in">
  {logo("big")}
  <p class="cover-sub fx up" style="--d:1.5s">קמפיין קהילתי בצופים לדחיית הסמארטפון הראשון</p>
  <p class="fx pop" style="--d:2s">{stamp("שלד וכיוון · פתוח להחלטות")}</p>
</div>
<div class="cover-by fx up" style="--d:2.3s"><img src="media/parents-logo.webp" alt="הלוגו של הנהגת ההורים" width="168" height="96"><span>הנהגת ההורים, בית ספר יונתן, צופים · דצמבר 2026</span></div>
''', "cover")

# ------------------------------------------------------------------ 2 · the gate and the pocket
stars = "".join(f'<circle class="tw" style="--i:{i}" cx="{x}" cy="{y}" r="{r}" fill="#F6DA5E"/>' for i, (x, y, r) in enumerate(
    [(70, 60, 4), (190, 110, 3), (300, 50, 5), (420, 95, 3), (560, 60, 4), (680, 120, 3), (120, 170, 3), (630, 200, 4)]))
gate = f'''<svg viewBox="0 0 760 500" aria-hidden="true"><g filter="url(#torn)"><rect x="8" y="8" width="744" height="484" fill="#1E2A6B"/></g>
{stars}<g filter="url(#rough)"><circle cx="640" cy="92" r="40" fill="#F6DA5E"/><circle cx="622" cy="80" r="38" fill="#1E2A6B"/>
<path d="M8 400 C150 350 330 372 470 392 S700 360 752 380 V492 H8Z" fill="#2E6B1C"/>
<rect x="500" y="230" width="150" height="170" fill="#6B5AA6"/><path d="M484 236 L575 170 L666 236Z" fill="#4E3F86"/>
<circle cx="575" cy="300" r="74" fill="#FFE38A" opacity=".16"/><rect x="540" y="262" width="70" height="66" fill="#FFE38A"/>
<circle cx="575" cy="288" r="13" fill="#E9B98C"/><path d="M558 284 h34 l-6 -12 h-22z" fill="#0F2147"/><path d="M555 328 q20 -30 40 0z" fill="#0F2147"/>
<rect x="452" y="318" width="20" height="82" fill="#D9DCE8"/><rect x="96" y="344" width="16" height="56" fill="#D9DCE8"/></g>
<g class="arm" filter="url(#rough)"><rect x="104" y="326" width="360" height="24" fill="#F5F2E8"/><rect x="104" y="326" width="52" height="24" fill="#DD3B40"/><rect x="208" y="326" width="52" height="24" fill="#DD3B40"/><rect x="312" y="326" width="52" height="24" fill="#DD3B40"/><rect x="416" y="326" width="48" height="24" fill="#DD3B40"/></g></svg>'''
chips = "".join(f'<g class="chip" style="--x:{x}px;--y:{y}px;--i:{i}"><{shape} fill="{c}"/></g>' for i, (x, y, c, shape) in enumerate([
    (-250, -210, "#DD3B40", 'circle r="16"'), (-120, -260, "#FECC0C", 'rect x="-14" y="-14" width="28" height="28" rx="5"'), (60, -270, "#8CC63F", 'path d="M0 -18 L17 12 L-17 12Z"'),
    (230, -220, "#F08A3C", 'circle r="14"'), (290, -90, "#C98BD9", 'rect x="-13" y="-13" width="26" height="26" rx="13"'), (-310, -80, "#55C3F0", 'path d="M0 -16 L15 10 L-15 10Z"'), (150, -160, "#DD3B40", 'rect x="-11" y="-11" width="22" height="22" rx="4"')]))
pocket = f'''<svg viewBox="0 0 760 500" aria-hidden="true"><g filter="url(#torn)"><rect x="8" y="8" width="744" height="484" fill="#2B2F7A"/></g>
<g filter="url(#rough)"><path d="M8 250 H752 V492 H8Z" fill="#3F6DB5"/>
<circle class="glow" cx="380" cy="205" r="120" fill="#8FD3FF" opacity=".22"/>
<rect x="318" y="96" width="124" height="230" rx="18" fill="#0E1226"/><rect x="330" y="112" width="100" height="170" rx="6" fill="#8FD3FF"/>
<path d="M226 250 H534 V392 Q534 452 474 452 H286 Q226 452 226 392Z" fill="#2F5A9E"/></g>
<path d="M244 268 H516 V388 Q516 434 470 434 H290 Q244 434 244 388Z" fill="none" stroke="#F2D27A" stroke-width="4" stroke-dasharray="12 9"/>
<g transform="translate(380 190)">{chips}</g></svg>'''
slide(f'''
<div class="pad">
  <h2 class="mega fx up">בשער של צופים יש תמיד שומר.<br><span class="yl">בכיס של הילד אין.</span></h2>
  <div class="pair">
    <figure class="fx up" style="--d:.5s">{gate}<figcaption>בשער עוצרים כל מי שנכנס</figcaption></figure>
    <figure class="fx up" style="--d:1.1s">{pocket}<figcaption>דרך הכיס נכנס כל העולם</figcaption></figure>
  </div>
</div>''', "night")

# ------------------------------------------------------------------ 3 · the problem, one verified fact
slide(f'''
<div class="pad split">
  <div class="txt">
    <p class="kicker fx up">הבעיה · מה המחקר מצא</p>
    <h2 class="fx up" style="--d:.15s">ילד שישן ליד טלפון ישן <span class="hl">20 דקות פחות</span></h2>
    <p class="lead fx up" style="--d:.5s">בכל לילה שלפני יום לימודים. חמישה לילות כאלה הם כמעט שעתיים בשבוע.</p>
    <div class="fx up" style="--d:.8s">
      {src(f"מקור: {en('Falbe et al., Pediatrics, 2015')} · 2,048 תלמידי כיתות ד' ו-ז' · מחקר חתך: מראה קשר, לא סיבה")}
    </div>
    <div class="paper note fx up" style="--d:1.1s"><i class="tape"></i>
      <p>גם מכשיר שנמצא בחדר ולא בשימוש קשור לפחות שינה.</p>
      {src(f"מקור: {en('Carter et al., JAMA Pediatrics, 2016')} · סקירה של 20 מחקרים, 125,198 ילדים")}
    </div>
  </div>
  <div class="vis">
    <div class="photo fx pop" style="--d:.3s"><i class="tape"></i><i class="tape t2"></i>
      <video data-auto muted loop playsinline preload="metadata" poster="media/night-poster.jpg" width="405" height="720" aria-label="קטע מפרק 1: ילד במיטה עם טלפון דולק">
        <source src="media/night.mp4" type="video/mp4"><source src="media/night.webm" type="video/webm"></video>
      <span class="cap">מתוך פרק 1 של הקמפיין</span>
    </div>
  </div>
</div>''')

# ------------------------------------------------------------------ 4 · a class decision
random.seed(7)
alone = random.sample(range(30), 1)
half = set(random.sample(range(30), 15))


def kids(yes, delay):
    return "".join(f'<i class="kid{" y" if i in yes else ""}" style="--i:{i};--d:{delay}s"></i>' for i in range(30))


slide(f'''
<div class="pad">
  <p class="kicker fx up">הבעיה · למה קונים בכל זאת</p>
  <h2 class="fx up" style="--d:.15s">זו לא החלטה של משפחה אחת. <span class="hl">זו החלטה של כיתה.</span></h2>
  <div class="classes">
    <figure class="fx up" style="--d:.5s"><div class="grid30">{kids(alone, 0.9)}</div><figcaption><b>לבד:</b> הילד היחיד בלי טלפון חכם</figcaption></figure>
    <div class="arrow fx pop" style="--d:1.5s" aria-hidden="true"><svg viewBox="0 0 120 60" width="150"><path d="M112 30 H22 M44 10 L18 30 L44 50" fill="none" stroke="#0F2147" stroke-width="8" stroke-linecap="round" stroke-linejoin="round" filter="url(#rough)"/></svg></div>
    <figure class="fx up" style="--d:1.7s"><div class="grid30">{kids(half, 2.0)}</div><figcaption><b>ביחד:</b> חצי כיתה מחכה, ואף אחד לא לבד</figcaption></figure>
  </div>
  <div class="srcrow fx up" style="--d:2.6s">
    {src(f"בניסויי מעבדה, כמחצית מהמשתתפים שיתפו פעולה רק כשגם האחרים שיתפו · {en('Fischbacher, Gächter &amp; Fehr, Economics Letters, 2001')}")}
    {src(f"סטודנטים היו מוכנים לשלם כדי שכולם יתנתקו יחד מרשת חברתית · {en('Bursztyn et al., 2024')}, נייר עבודה")}
    <p class="src miss">חסר: נתון מצופים. סקר הפתיחה של הקמפיין ימדוד את זה. הציור הוא המחשה.</p>
  </div>
</div>''')

# ------------------------------------------------------------------ 5 · why a lecture alone is not enough
slide(f'''
<div class="pad split wide-vis">
  <div class="txt">
    <p class="kicker fx up">למה לא רק הרצאה</p>
    <h2 class="fx up" style="--d:.15s;font-size:64px">הרצאה אחת מעוררת.<br>היא <span class="hl">לא משנה נורמה.</span></h2>
    <p class="lead fx up" style="--d:.5s">למחרת בבוקר, "לכולם יש" עדיין שם.</p>
    <div class="paper note fx up" style="--d:.9s"><i class="tape"></i>
      <p>בניסוי מבוקר ב-1,520 משפחות, רוב ההורים מילאו תוכנית מסכים משפחתית. במדד המרכזי לא נמצא שינוי מובהק.</p>
      {src(f"מקור: {en('Moreno et al., JAMA Pediatrics, 2021')}")}
    </div>
    <p class="src miss fx up" style="--d:1.2s">חסר מקור ישיר: לא מצאנו מחקר שמשווה הרצאה בודדת לקמפיין מתמשך.</p>
  </div>
  <div class="vis">
    <svg class="chart" viewBox="0 0 900 600" direction="ltr" role="img" aria-label="המחשה: הרצאה בלבד יוצרת שיא קצר שדועך. בקמפיין מלא תשומת הלב עולה עם הטיזרים, קופצת אחרי ההרצאה, מגיעה לשיא בחתימה על האמנה, יורדת מעט, ונשארת גבוהה">
      <path d="M70 40 V520 H870" fill="none" stroke="#0F2147" stroke-width="5" stroke-linecap="round" filter="url(#rough)"/>
      <path d="M852 506 L874 520 L852 534" fill="none" stroke="#0F2147" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
      <path class="draw l1" pathLength="1" d="M80 500 H330 C356 500 360 150 384 150 C412 150 430 470 620 492 L860 500" fill="none" stroke="#DD3B40" stroke-width="9" stroke-linecap="round"/>
      <path class="draw l2" pathLength="1" d="M80 500 C150 500 190 452 240 440 S340 404 376 392 C392 386 388 304 404 292 S520 190 610 160 C690 140 770 214 860 226" fill="none" stroke="#4E9A1E" stroke-width="9" stroke-linecap="round"/>
      <g class="fx pop" style="--d:2.2s"><circle cx="240" cy="440" r="16" fill="#4E9A1E"/><circle cx="404" cy="292" r="16" fill="#4E9A1E"/><circle cx="610" cy="160" r="22" fill="#FECC0C" stroke="#0F2147" stroke-width="4"/><circle cx="860" cy="226" r="16" fill="#4E9A1E"/></g>
      <g font-family="Rubik, Arial, sans-serif" font-size="27" fill="#0F2147" text-anchor="middle">
        <text x="196" y="408">טיזרים</text><text x="292" y="336">הרצאה</text><text x="610" y="118">חתימה על האמנה</text>
        <text x="250" y="140" fill="#DD3B40" font-weight="600">הרצאה בלבד</text><text x="770" y="282" fill="#3C7A12" font-weight="600">קמפיין מלא</text>
        <text x="470" y="566" fill="#5A6482" font-size="24">הזמן</text>
        <text x="40" y="290" fill="#5A6482" font-size="24" transform="rotate(-90 40 290)">תשומת הלב של ההורים</text>
      </g>
    </svg>
    <p class="src center">המחשה של ההיגיון. זה לא נתון מדוד.</p>
  </div>
</div>''')

# ------------------------------------------------------------------ 6 · the journey
slide(f'''
<div class="pad">
  <p class="kicker fx up">הקמפיין</p>
  <h2 class="fx up" style="--d:.15s">הופכים ערב אחד ל<span class="hl">מסלול של ארבעה חודשים</span></h2>
  <div class="journey">
    <svg viewBox="0 0 1650 560" preserveAspectRatio="none" aria-hidden="true">
      <path d="M0 470 C260 410 520 460 830 440 S1400 410 1650 455 V560 H0Z" fill="#8CC63F" opacity=".5" filter="url(#rough)"/>
      <path d="M0 505 C300 455 700 520 1000 485 S1500 475 1650 500 V560 H0Z" fill="#4E9A1E" opacity=".75" filter="url(#rough)"/>
      <path class="draw road" pathLength="1" d="M1640 110 C1580 60 1500 60 1440 110 C1330 200 1090 200 980 110 C870 20 630 20 520 110" fill="none" stroke="#0F2147" stroke-width="9" stroke-linecap="round"/>
      <path class="fx fade" style="--d:2.6s" d="M520 110 C410 200 250 200 150 110" fill="none" stroke="#0F2147" stroke-width="9" stroke-linecap="round" stroke-dasharray="4 24"/>
    </svg>
    <div class="stop s1 fx pop" style="--d:.8s"><span class="n">1</span><h3>טיזרים ושיח ביישוב</h3><p>סרטון קצר בכל שבוע, ושמש צהובה ברחובות</p><small>ינואר</small></div>
    <div class="stop s2 fx pop" style="--d:1.4s"><span class="n big">2</span><h3>ההרצאה</h3><p>הנקודה המרכזית: ערב הורים</p><small>פברואר</small></div>
    <div class="stop s3 fx pop" style="--d:2s"><span class="n">3</span><h3>האמנה</h3><p>ההורים חותמים, ביחד</p><small>מרץ-אפריל</small></div>
    <div class="stop s4 fx pop" style="--d:2.7s"><span class="n maybe">4</span><h3>טלפון בסיסי בהנחה</h3><p>קוד קופון, דרך המשפיעניות</p>{stamp("אולי")}</div>
  </div>
  <p class="src fx up" style="--d:3s">לוח הזמנים הוא הצעה, ופתוח לשינוי.</p>
</div>''')

# ------------------------------------------------------------------ 7 · station 1: teasers
slide(f'''
<div class="pad split">
  <div class="txt">
    <p class="kicker fx up">תחנה 1 · טיזרים ושיח</p>
    <h2 class="fx up" style="--d:.15s">עד ההרצאה, היישוב <span class="hl">כבר מדבר על זה</span></h2>
    <ul class="points">
      <li class="fx up" style="--d:.5s"><b>סרטון של 40 שניות,</b> פעם בשבוע, בקבוצות ההורים</li>
      <li class="fx up" style="--d:.7s"><b>שמש צהובה</b> שמופיעה ברחובות, בלי הסבר</li>
      <li class="fx up" style="--d:.9s"><b>שלט בשער:</b> "בשער יש תמיד שומר. בכיס של הילד אין."</li>
    </ul>
    <p class="fx pop" style="--d:1.3s">{stamp("הסרטון הראשון כבר מוכן", "ok")}</p>
  </div>
  <div class="vis">
    <div class="phone fx pop" style="--d:.3s">
      <div class="screen">
        <video id="pilot" playsinline preload="metadata" poster="media/pilot-poster.jpg" width="414" height="736" aria-label="פרק 1 של הקמפיין: שינה">
          <source src="media/pilot.mp4" type="video/mp4"><source src="media/pilot.webm" type="video/webm"></video>
        <button class="play" id="playbtn" type="button" aria-label="נגנו את פרק 1 עם קול"><svg viewBox="0 0 100 100" width="130"><circle cx="50" cy="50" r="46" fill="#FECC0C" stroke="#0F2147" stroke-width="5"/><path d="M40 28 L74 50 L40 72Z" fill="#0F2147"/></svg></button>
      </div>
    </div>
    <p class="src center">פרק 1 · 37 שניות, עם קריינות · לחצו כדי לנגן</p>
  </div>
</div>''')

# ------------------------------------------------------------------ 8 · station 2: the lecture
random.seed(3)
order = list(range(200))
random.shuffle(order)
rank = {seat: k for k, seat in enumerate(order)}
tones = ["#0F2147", "#4E9A1E", "#DD3B40", "#6B5AA6", "#F08A3C"]
seats = "".join(f'<i style="--i:{rank[i]};--c:{tones[(i * 7 + i // 20) % 5]}"></i>' for i in range(200))
slide(f'''
<div class="pad split wide-vis">
  <div class="txt">
    <p class="kicker fx up">תחנה 2 · ההרצאה</p>
    <h2 class="fx up" style="--d:.15s">ההרצאה היא <span class="hl">השיא של המסלול,</span> לא ההתחלה שלו</h2>
    <ul class="points">
      <li class="fx up" style="--d:.5s">ההורים מגיעים אחרי <b>שבועות של סרטונים</b></li>
      <li class="fx up" style="--d:.7s"><b>מתנדבים מביאים</b> משפחות, אחת-אחת</li>
      <li class="fx up" style="--d:.9s">יוצאים ממנה <b>עם האמנה ביד</b></li>
    </ul>
    <p class="fx pop" style="--d:1.3s">{stamp("פתוח: תאריך, אולם וקהל היעד")}</p>
  </div>
  <div class="vis">
    <div class="hall fx up" style="--d:.3s">
      <div class="stage"><span class="screenbox">{mark(120)}</span><span class="lectern"></span></div>
      <div class="seats">{seats}</div>
    </div>
    <p class="src center">ערב הורים עם ד"ר דרור קריקון · היעד המוצע: 200 הורים באולם<br>ובאותו שבוע, הרצאה שלו לתלמידי ד'-ו' בבית הספר</p>
  </div>
</div>''')

# ------------------------------------------------------------------ 9 · station 3: the pact
lanes = "".join(f'''<g transform="translate({190 + k * 215} 0)"><rect x="0" y="30" width="170" height="470" rx="18" fill="#FFFDF5" stroke="#0F2147" stroke-width="4" filter="url(#rough)"/>
<g class="rise" style="--to:{to}px;--i:{k}"><circle cx="85" cy="450" r="48" fill="#FECC0C"/></g>
<path d="M2 470 Q60 425 110 448 Q150 462 168 478 V498 H2Z" fill="#4E9A1E" filter="url(#rough)"/></g>''' for k, to in enumerate([-255, -228, -288]))
slide(f'''
<div class="pad split wide-vis">
  <div class="txt">
    <p class="kicker fx up">תחנה 3 · האמנה</p>
    <h2 class="fx up" style="--d:.15s">האמנה הופכת <span class="hl">"אני" ל"אנחנו"</span></h2>
    <div class="paper pact fx up" style="--d:.6s"><i class="tape"></i>
      <p class="pt">אמנת עוד קצת ילדות</p>
      <p>לא נקנה לילד שלנו טלפון חכם לפני סוף כיתה ו'.</p>
      <p>ההתחייבות בתוקף רק כש<b>חצי מהורי השכבה</b> חתמו.</p>
    </div>
    <p class="fx pop" style="--d:1.2s">{stamp("פתוח: אילו שכבות חותמות")}</p>
  </div>
  <div class="vis">
    <svg class="lanes" viewBox="0 0 830 540" role="img" aria-label="המחשה: בכל שכבה שמש שעולה עם מספר החותמים, עד מעל לקו של חמישים אחוזים">
      {lanes}
      <path d="M20 265 H810" stroke="#DD3B40" stroke-width="5" stroke-dasharray="16 12" stroke-linecap="round"/>
      <g font-family="Rubik, Arial, sans-serif" fill="#DD3B40" text-anchor="middle" font-weight="700"><text x="98" y="246" font-size="50">50%</text><text x="98" y="304" font-size="27">מהשכבה</text></g>
    </svg>
    <p class="src center">שמש לכל שכבה, שעולה עם החתימות · המחשה</p>
  </div>
</div>''')

# ------------------------------------------------------------------ 10 · station 4: the group purchase
box = '''<svg viewBox="0 0 560 480" aria-hidden="true"><g filter="url(#rough)">
<g class="hop" style="--i:0"><rect x="150" y="70" width="78" height="190" rx="12" fill="#0F2147"/><rect x="161" y="84" width="56" height="62" rx="4" fill="#B9E4FF"/><g fill="#F5F2E8"><circle cx="172" cy="170" r="6"/><circle cx="189" cy="170" r="6"/><circle cx="206" cy="170" r="6"/><circle cx="172" cy="190" r="6"/><circle cx="189" cy="190" r="6"/><circle cx="206" cy="190" r="6"/></g></g>
<g class="hop" style="--i:1"><rect x="244" y="40" width="78" height="200" rx="12" fill="#4E9A1E"/><rect x="255" y="54" width="56" height="62" rx="4" fill="#E9F6C9"/><g fill="#F5F2E8"><circle cx="266" cy="140" r="6"/><circle cx="283" cy="140" r="6"/><circle cx="300" cy="140" r="6"/><circle cx="266" cy="160" r="6"/><circle cx="283" cy="160" r="6"/><circle cx="300" cy="160" r="6"/></g></g>
<g class="hop" style="--i:2"><rect x="338" y="80" width="78" height="180" rx="12" fill="#DD3B40"/><rect x="349" y="94" width="56" height="62" rx="4" fill="#FFE3E3"/><g fill="#F5F2E8"><circle cx="360" cy="180" r="6"/><circle cx="377" cy="180" r="6"/><circle cx="394" cy="180" r="6"/><circle cx="360" cy="200" r="6"/><circle cx="377" cy="200" r="6"/><circle cx="394" cy="200" r="6"/></g></g>
<path d="M70 230 H490 L460 450 H100Z" fill="#C99A5B"/><path d="M70 230 L20 180 H170 L200 230Z" fill="#B58647"/><path d="M490 230 L540 180 H390 L360 230Z" fill="#B58647"/>
<rect x="250" y="230" width="60" height="220" fill="#E6D2A8" opacity=".85"/></g></svg>'''
slide(f'''
<div class="pad">
  <p class="kicker fx up">תחנה 4 · רכישה מרוכזת &nbsp;{stamp("אולי · פתוח להחלטה")}</p>
  <h2 class="fx up" style="--d:.15s">"אנחנו לוקחים מכם <span class="hl">את העול"</span></h2>
  <div class="burden">
    <div class="boxart fx pop" style="--d:.4s">{box}</div>
    <div class="three">
      <div class="paper fx up" style="--d:.6s"><i class="tape"></i><h3>הזמנה מרוכזת</h3><p>מחיר קבוצתי אחד, מספק אחד</p></div>
      <div class="paper fx up" style="--d:.85s"><i class="tape"></i><h3>קישור אחד</h3><p>בוחרים, מזמינים, ואוספים ביישוב</p></div>
      <div class="paper fx up" style="--d:1.1s"><i class="tape"></i><h3>המחקר כבר נעשה</h3><p>בדקנו אילו טלפונים בסיסיים עובדים, וכמה הם עולים</p></div>
    </div>
  </div>
  <p class="src fx up" style="--d:1.5s">טלפון בסיסי החל מ-172 ₪ · בדיקת מחירים בחנויות בארץ, נובמבר 2026 · המינוח ("בסיסי" או "כשר") פתוח</p>
</div>''')

# ------------------------------------------------------------------ 11 · channels
ICON = {
    "play": '<svg viewBox="0 0 60 60" width="64"><rect x="4" y="10" width="52" height="40" rx="9" fill="#DD3B40"/><path d="M25 21 L41 30 L25 39Z" fill="#fff"/></svg>',
    "chat": '<svg viewBox="0 0 60 60" width="64"><path d="M6 12 h48 v30 h-26 l-12 10 v-10 h-10z" fill="#4E9A1E"/><g fill="#fff"><circle cx="20" cy="27" r="4"/><circle cx="30" cy="27" r="4"/><circle cx="40" cy="27" r="4"/></g></svg>',
    "horn": '<svg viewBox="0 0 60 60" width="64"><path d="M6 24 h12 l24 -14 v40 l-24 -14 h-12z" fill="#0F2147"/><path d="M12 36 l6 14 h8 l-5 -14z" fill="#0F2147"/><path d="M48 20 q9 10 0 20" fill="none" stroke="#F08A3C" stroke-width="5" stroke-linecap="round"/></svg>',
    "star": '<svg viewBox="0 0 60 60" width="64"><path d="M30 5 l7.5 16 17.5 2 -13 12 3.5 17.5 -15.5 -9 -15.5 9 3.5 -17.5 -13 -12 17.5 -2z" fill="#FECC0C" stroke="#0F2147" stroke-width="3" stroke-linejoin="round"/></svg>',
    "bot": '<svg viewBox="0 0 60 60" width="64"><path d="M30 6 v8" stroke="#0F2147" stroke-width="4" stroke-linecap="round"/><circle cx="30" cy="6" r="4" fill="#DD3B40"/><rect x="8" y="14" width="44" height="36" rx="12" fill="#6B5AA6"/><circle cx="22" cy="30" r="5" fill="#fff"/><circle cx="38" cy="30" r="5" fill="#fff"/><path d="M22 41 h16" stroke="#fff" stroke-width="4" stroke-linecap="round"/></svg>',
}
slide(f'''
<div class="pad">
  <p class="kicker fx up">ערוצי ההפצה</p>
  <h2 class="fx up" style="--d:.15s">אתר אחד מרכז הכול. <span class="hl">חמישה ערוצים מובילים אליו.</span></h2>
  <div class="hub">
    <svg viewBox="0 0 1650 640" preserveAspectRatio="none" aria-hidden="true">
      <g fill="none" stroke="#0F2147" stroke-width="5" stroke-dasharray="6 16" stroke-linecap="round" class="flow">
        <path d="M1420 110 L825 390"/><path d="M1420 470 L825 390"/><path d="M825 62 L825 390"/><path d="M230 110 L825 390"/><path d="M230 470 L825 390"/>
      </g>
    </svg>
    <div class="site paper fx pop" style="--d:.4s"><i class="tape"></i><span class="dots"><i></i><i></i><i></i></span><h3>אתר הקמפיין</h3><p>הסרטונים · המחקר והמקורות<br>האמנה · רשימת החתומים</p></div>
    <div class="node n1 fx pop" style="--d:.7s"><span class="ic">{ICON["play"]}</span><b>סרטונים</b></div>
    <div class="node n2 fx pop" style="--d:.85s"><span class="ic">{ICON["chat"]}</span><b>קבוצות ההורים</b></div>
    <div class="node n3 fx pop" style="--d:1s"><span class="ic">{ICON["horn"]}</span><b>המזכירות</b></div>
    <div class="node n4 fx pop" style="--d:1.15s"><span class="ic">{ICON["star"]}</span><b>משפיעניות היישוב</b></div>
    <div class="node n5 fx pop" style="--d:1.3s"><span class="ic">{ICON["bot"]}</span><b>צ'אטבוט</b></div>
  </div>
</div>''')

# ------------------------------------------------------------------ 12 · guerrilla
G = [
    ("השמש הצהובה", "100 עיגולי קרטון צהובים מופיעים ברחובות בלילה אחד, בלי מילה", "כ-300 ₪",
     '<path d="M70 250 V60" stroke="#0F2147" stroke-width="10" stroke-linecap="round"/><path d="M70 66 q40 -20 70 0" fill="none" stroke="#0F2147" stroke-width="8" stroke-linecap="round"/><circle cx="92" cy="150" r="34" fill="#FECC0C"/><path d="M180 250 V150 M250 250 V150 M320 250 V150 M170 170 H335 M170 215 H335" stroke="#B58647" stroke-width="9" stroke-linecap="round"/><circle cx="215" cy="190" r="28" fill="#FECC0C"/><circle cx="292" cy="192" r="24" fill="#FECC0C"/>'),
    ("שלט השער", "המשפט של הקמפיין, מול כל מי שנכנס ליישוב", "כ-700 ₪",
     '<path d="M90 250 V110 M270 250 V110" stroke="#0F2147" stroke-width="10" stroke-linecap="round"/><rect x="50" y="40" width="260" height="120" rx="8" fill="#FFFDF5" stroke="#0F2147" stroke-width="6"/><path d="M80 78 H280 M100 108 H260" stroke="#0F2147" stroke-width="9" stroke-linecap="round"/><path d="M120 134 H240" stroke="#FECC0C" stroke-width="12" stroke-linecap="round"/>'),
    ("מוזיאון הילדות", "תמונות של ההורים כילדים, במסדרון ביום ההורים", "כ-450 ₪",
     '<path d="M20 60 Q180 100 340 60" fill="none" stroke="#0F2147" stroke-width="5"/><g stroke="#0F2147" stroke-width="5"><rect x="40" y="84" width="74" height="92" fill="#FFFDF5" transform="rotate(-5 77 130)"/><rect x="142" y="98" width="74" height="92" fill="#FFFDF5"/><rect x="246" y="86" width="74" height="92" fill="#FFFDF5" transform="rotate(6 283 132)"/></g><circle cx="77" cy="120" r="14" fill="#F08A3C"/><circle cx="179" cy="134" r="14" fill="#4E9A1E"/><circle cx="283" cy="122" r="14" fill="#6B5AA6"/><path d="M58 160 q19 -26 38 0 M160 174 q19 -26 38 0 M264 162 q19 -26 38 0" fill="none" stroke="#0F2147" stroke-width="6" stroke-linecap="round"/>'),
    ("קיר המייסדים", "שמות המשפחות שחתמו עד הטקס. אחר כך הוא נסגר", "כ-850 ₪",
     '<rect x="40" y="50" width="280" height="190" rx="10" fill="#0F2147"/><circle cx="180" cy="50" r="30" fill="#FECC0C"/><g stroke="#FFFDF5" stroke-width="8" stroke-linecap="round"><path d="M70 110 H150 M190 110 H290 M70 145 H130 M170 145 H290 M70 180 H170 M210 180 H290 M70 212 H140 M180 212 H260"/></g>'),
]
cards = "".join(f'''<figure class="polaroid fx up" style="--d:{.45 + i * .25}s;--r:{r}deg"><i class="tape"></i><svg viewBox="0 0 360 270" aria-hidden="true"><rect width="360" height="270" fill="{bg}"/><g filter="url(#rough)">{art}</g></svg>
<figcaption><h3>{t}</h3><p>{d}</p><span class="chipcost">{c}</span></figcaption></figure>''' for i, ((t, d, c, art), r, bg) in enumerate(zip(G, [-2.5, 1.5, -1, 2.5], ["#DCEBFF", "#E9F6C9", "#FFF1BD", "#F3E3F7"])))
slide(f'''
<div class="pad">
  <p class="kicker fx up">גרילה</p>
  <h2 class="fx up" style="--d:.15s">התקציב קטן, אז <span class="hl">הרעיונות חייבים להיות חכמים</span></h2>
  <div class="polaroids">{cards}</div>
  <p class="src fx up" style="--d:1.6s">העלויות הן הערכה ראשונית שלנו. הסרטונים מופקים בהתנדבות.</p>
</div>''')

# ------------------------------------------------------------------ 13 · research
R = [
    ("שינה", "Carter et al., JAMA Pediatrics, 2016<br>Falbe et al., Pediatrics, 2015", "ok", "אומת"),
    ("קשב ולמידה", "Nivins et al., Pediatrics Open Science, 2026<br>Ra et al., JAMA, 2018<br>Beland &amp; Murphy, Labour Economics, 2016", "ok", "אומת"),
    ("מצב רוח והתנהגות", "Barzilay et al., Pediatrics, 2026<br>Riehm et al., JAMA Psychiatry, 2019<br>Xiao et al., JAMA, 2025", "ok", "אומת"),
    ("בריונות ופגיעה ברשת", "Aizenkot &amp; Kashy-Rosenbaum, 2021<br><span dir='rtl'>הדוח השנתי של מוקד 105, 2025</span>", "ok", "אומת"),
    ("ראייה", "Ha et al., JAMA Network Open, 2025", "ok", "אומת"),
    ("חשיפה לתוכן מיני", "Common Sense Media, 2023", "mid", "סקר, לא עבר שיפוט"),
    ('"אבל לכולם יש"', "Bursztyn et al., 2024", "mid", "נייר עבודה"),
    ("הנחיות משרד הבריאות", "ספטמבר 2026, כפי שדווח ב-Ynet", "mid", "דיווח עיתונאי"),
]
rc = "".join(f'<div class="rcard fx up" style="--d:{.4 + i * .1:.2f}s"><h3>{t}</h3><p dir="{"rtl" if "משרד" in t else "ltr"}">{s}</p><span class="tag {k}">{lab}</span></div>' for i, (t, s, k, lab) in enumerate(R))
slide(f'''
<div class="pad">
  <p class="kicker fx up">הבסיס</p>
  <h2 class="fx up" style="--d:.15s">לכל טענה יש מקור, <span class="hl">וכל מקור נבדק</span></h2>
  <div class="rgrid">{rc}</div>
  <p class="src fx up" style="--d:1.4s"><b>אומת:</b> המספר נבדק מול המאמר או הדוח עצמו. שני מקורות ירדו אחרי הבדיקה: <span dir="ltr">Ward 2017</span> (שחזור נכשל) ו-<span dir="ltr">Sherman 2016</span> (לא מראה נזק). כל מקור יופיע באתר, ליד הסרטון שלו.</p>
</div>''')

# ------------------------------------------------------------------ 14 · the result
slide(f'''
<div class="pad split">
  <div class="txt">
    <p class="kicker fx up">התוצאה הרצויה</p>
    <h2 class="fx up" style="--d:.15s">ילד שמחכה, עם <span class="hl">חברים שמחכים איתו</span></h2>
    <p class="lead fx up" style="--d:.5s">היעד המוצע: חצי מההורים בכל שכבה חותמים, עד אפריל 2027.</p>
    <div class="paper note fx up" style="--d:.9s"><i class="tape"></i>
      <p>בארץ זה כבר קורה: "מהפכת הקשב" מלווה תהליכי אמנה ב-11 רשויות וביותר מ-120 בתי ספר.</p>
      {src("מקור: Ynet, 5 ביוני 2026")}
    </div>
    <p class="fx pop" style="--d:1.3s">{stamp("היעד פתוח להחלטה")}</p>
  </div>
  <div class="vis">
    <svg class="bars" viewBox="0 0 640 600" role="img" aria-label="בבית ספר אחד באנגליה ירד שיעור בעלי הסמארטפון בשכבת בני עשר עד אחת עשרה משבעים וחמישה אחוזים לשנים עשר אחוזים">
      <path d="M40 520 H600" stroke="#0F2147" stroke-width="5" stroke-linecap="round" filter="url(#rough)"/>
      <rect class="grow" style="--i:0" x="370" y="70" width="150" height="450" fill="#7C87A8" filter="url(#rough)"/>
      <rect class="grow" style="--i:1" x="120" y="448" width="150" height="72" fill="#FECC0C" stroke="#0F2147" stroke-width="4" filter="url(#rough)"/>
      <g font-family="'Playpen Sans Hebrew', Rubik, Arial, sans-serif" font-weight="800" fill="#0F2147" text-anchor="middle"><text x="445" y="54" font-size="60">75%</text><text x="195" y="430" font-size="72">12%</text></g>
      <g font-family="Rubik, Arial, sans-serif" font-size="28" fill="#0F2147" text-anchor="middle"><text x="445" y="562">לפני</text><text x="195" y="562">אחרי</text></g>
    </svg>
    <p class="src center">ילדים עם סמארטפון בשכבת בני 10-11, בבית ספר אחד באנגליה שבו נרשמו לאמנה כ-40% מההורים<br>מקור: {en("Veramendi, IFS Working Paper 26/45, 2026")} · נייר עבודה, טרם עבר שיפוט</p>
  </div>
</div>''')

# ------------------------------------------------------------------ 15 · open decisions
O = [("מי חותם", "אילו שכבות, ומה הרף"), ("במי מתמקדים השנה", "השכבות שבהן הכי אפקטיבי להשפיע"), ("טלפון בסיסי בהנחה", "איזה ספק, ואילו מכשירים"),
     ("התאריכים", "ערב ההורים ומועד החתימה"), ("התקציב", "כמה, ומאילו מקורות")]
oc = "".join(f'<div class="paper open fx up" style="--d:{.4 + i * .15:.2f}s;--r:{r}deg"><i class="tape"></i><span class="q">?</span><h3>{t}</h3><p>{d}</p></div>' for i, ((t, d), r) in enumerate(zip(O, [-1.5, 1, -1, 1.5, -1, 1])))
slide(f'''
<div class="pad">
  <p class="kicker fx up">מה פתוח</p>
  <h2 class="fx up" style="--d:.15s">זה שלד, לא תוכנית סגורה. <span class="hl">חמש החלטות עוד פתוחות.</span></h2>
  <div class="opens">{oc}</div>
</div>''')

# ------------------------------------------------------------------ 16 · budget
B = [("הרצאות", "כ-10,000 ₪", 25.0, "#0F2147"), ("סרטונים והפצה", "6,000-7,500 ₪", 18.25, "#4E9A1E"), ("מהלכים ואירועים ביישוב", "12,000-15,000 ₪", 38.0, "#F08A3C"), ("רזרבה ורעיונות אופציונליים", "2,000-7,500 ₪", 18.75, "#7C87A8")]
segs = "".join(f'<div class="seg" style="width:{w}%;--c:{c};--i:{i}"><b>{t}</b><span>{v}</span></div>' for i, (t, v, w, c) in enumerate(B))
CASH = ["היישוב", "המועצה האזורית: ביטחון קהילתי, עבודה קהילתית ונוער", "בית הספר", "דף תרומות של הקהילה, עם קבלה למס", "קרנות ידידים שפועלות ביהודה ושומרון"]
KIND = ["הרצאה להורים בחינם, ממוקד 105", "שתילים מקק\"ל לט\"ו בשבט", "חומרים של שבוע הגלישה הבטוחה, ממשרד החינוך"]
fc = "".join(f'<span class="fund fx pop" style="--d:{1.2 + i * .1:.2f}s">{f}</span>' for i, f in enumerate(CASH))
kc = "".join(f'<span class="fund kind fx pop" style="--d:{1.8 + i * .1:.2f}s">{f}</span>' for i, f in enumerate(KIND))
slide(f'''
<div class="pad">
  <p class="kicker fx up">תקציב מוערך</p>
  <h2 class="fx up" style="--d:.15s">סדר גודל של 30 עד 40 אלף ₪, <span class="hl">ולא רק מהיישוב</span></h2>
  <div class="budget fx up" style="--d:.5s">{segs}</div>
  <p class="src fx up" style="--d:.9s">הערכה ראשונית, פתוחה לשינוי. הפקת הסרטונים נעשית בהתנדבות, בלי עלות.</p>
  <h3 class="sub fx up" style="--d:1.1s">מאיפה אפשר לגייס &nbsp;{stamp("לבירור")}</h3>
  <div class="funds"><b class="fundlab fx up" style="--d:1.15s">כסף</b>{fc}</div>
  <div class="funds"><b class="fundlab fx up" style="--d:1.75s">במקום כסף</b>{kc}</div>
  <p class="src fx up" style="--d:2.3s">לא מצאנו קול קורא ארצי פתוח שוועד הורים יכול לזכות בו עד אפריל, ולכן המימון מקומי. בגפ"ן, התקרה להרצאה היא 400 ₪ לשעה (מדריך משרד החינוך לתשפ"ה).</p>
</div>''')

# ------------------------------------------------------------------ 17 · the ask
A = [("1", "גיבוי", "הקמפיין יוצא בברכת היישוב"), ("2", "ערוצים", "ערוצי המזכירות, ואישור לשילוט"), ("3", "דלתות", "עזרה בגיוס, מול המועצה וגורמים נוספים"), ("4", "השתתפות", "סכום מהיישוב לתקציב הקמפיין: כ-10,000 ₪")]
ac = "".join(f'<div class="paper ask fx up" style="--d:{.5 + i * .3:.1f}s"><i class="tape"></i><span class="n">{n}</span><h3>{t}</h3><p>{d}</p></div>' for i, (n, t, d) in enumerate(A))
slide(f'''
<div class="pad">
  <p class="kicker fx up">הבקשה</p>
  <h2 class="fx up" style="--d:.15s">ארבעה דברים שאנחנו <span class="hl">מבקשים מהמזכירות</span></h2>
  <div class="asks four">{ac}</div>
  <div class="closing fx up" style="--d:1.6s">{logo("end")}</div>
</div>''', "last")

# NEW-SLIDES-BEGIN
# ------------------------------------------------------------------ thanks
slide(f'''
<div class="thanks-in">
  <h2 class="thanks-word fx up"><span class="hl">תודה</span></h2>
  <p class="thanks-sub fx up" style="--d:.6s">נשמח לשאלות, להערות ולכיוונים</p>
  <div class="paper thanks-card fx pop" style="--d:1.1s;--r:-1.2deg"><i class="tape"></i>
    <img src="media/parents-logo.webp" alt="הלוגו של הנהגת ההורים, בית ספר יונתן, צופים" width="640" height="365">
  </div>
</div>
<div class="thanks-mark">{logo("thx")}</div>
''', "cover thanks", key="thanks")

# ------------------------------------------------------------------ more cheap guerrilla ideas
IDEAS = [
    ("מדבקה על כל חבילה", "בנקודת הדואר: \"חיכיתם לחבילה? גם לסמארטפון אפשר לחכות\"", "#FECC0C"),
    ("בלונים צהובים על הרכבים", "בוקר אחד, על המראה של כל רכב ביישוב", "#F08A3C"),
    ("קלאס בגיר על המדרכות", "הילדים מציירים, והשמש של הקמפיין בסוף המסלול", "#8CC63F"),
    ("תליון על ידית הדלת", "לכל בית: \"מה הילד שלכם עושה אחר הצהריים?\"", "#55C3F0"),
    ("מדבקה על שקית החלה", "במכולת, בכל יום שישי: שאלה אחת לשולחן", "#C98BD9"),
    ("סטיקרים לוואטסאפ", "חבילת סטיקרים של הקמפיין, לקבוצות ההורים", "#4E9A1E"),
    ("מכתב בתיק של הילד", "כל ילד כותב להורים מה הוא רוצה לעשות איתם", "#DD3B40"),
    ("סרט צהוב על שער בית הספר", "כל חתימה על האמנה מוסיפה סרט", "#FECC0C"),
    ("שלט בגן השעשועים", "\"כאן משחקים. הטלפון מחכה בתיק\"", "#F08A3C"),
    ("חפשו את השמש", "משחק חיפוש לילדים: 20 שמשות מוסתרות ביישוב", "#8CC63F"),
]
ideas = "".join(f'<div class="idea fx pop" style="--d:{.4 + i * .12:.2f}s;--c:{c};--r:{[-2, 1.5, -1, 2, -1.5][i % 5]}deg"><span class="dot">{i + 1}</span><h3>{t}</h3><p>{d}</p></div>' for i, (t, d, c) in enumerate(IDEAS))
slide(f'''
<div class="pad">
  <p class="kicker fx up">גרילה · עוד רעיונות</p>
  <h2 class="fx up" style="--d:.15s">ועוד עשרה רעיונות <span class="hl">שעולים כמעט כלום</span></h2>
  <div class="ideas">{ideas}</div>
  <p class="src fx up" style="--d:1.9s">רעיונות לבחירה, לא רשימת משימות. כל מה שמוצב במרחב הציבורי יתואם מראש עם המזכירות.</p>
</div>''', key="more")

# ------------------------------------------------------------------ logistics: removing the excuses
EXC = [
    ("אין לי זמן לחפש טלפון בסיסי", "מצאנו ספק זול והשגנו הנחה. קוד קופון אצל המשפיעניות, ומשלוח ליישוב", False),
    ("אני לא יודע מה נכון", "המחקר כבר נעשה: סרטון של 40 שניות, ומקור לכל טענה", False),
    ("מה אני עונה לילד?", "דף תשובות מוכן, וצ'אטבוט בוואטסאפ", False),
    ("אין לי איך להגיע להרצאה", "מתנדב שמתאם ומזכיר, ושמרטפייה לילדים", False),
    ("אבל קבוצת הכיתה", "ההודעות עוברות להורים, ודף קשר מודפס לכל כיתה", False),
    ("אין לי כוח לטפסים", "חתימה על האמנה בדקה, בקישור אחד", False),
    ("אין לי מה להעלות", "למשפיעניות ולשגרירים: סרטונים, תבניות ודף עובדות מוכנים", False),
    ("זו עוד עבודה בשבילנו", "למזכירות ולבית הספר: הצוות מפיק, מארגן ומביא הכול מוכן", False),
]
exc = "".join(f'<div class="exc fx up" style="--d:{.4 + i * .14:.2f}s"><p class="say"><span class="strike" style="--i:{i}">"{q}"</span></p><p class="do">{a}{" &nbsp;" + stamp("אולי") if maybe else ""}</p></div>' for i, (q, a, maybe) in enumerate(EXC))
slide(f'''
<div class="pad">
  <p class="kicker fx up">תחנה 4 · לוגיסטיקה</p>
  <h2 class="fx up" style="--d:.15s">"אנחנו לוקחים מכם <span class="hl">את העול"</span></h2>
  <p class="lead fx up" style="--d:.3s">הצוות מוריד מראש כל תירוץ לוגיסטי שיכול לעכב הורה, שותף או מוסד.</p>
  <div class="excs">{exc}</div>
  <p class="src fx up" style="--d:1.8s">הטלפון: אנחנו מוצאים ספק זול, סוגרים הנחה, בודקים שקוד הקופון עובד, ודואגים למשלוח או להובלה אם צריך. מי שמעדיף יכול גם להזמין במרוכז.<br>מחיר היום: החל מ-172 ₪, לפי בדיקה בחנויות בארץ, נובמבר 2026 · השמרטפייה תלויה בתיאום עם הסניף</p>
</div>''', key="logistics")

# ------------------------------------------------------------------ the WhatsApp chatbot
CHAT = [("q", "הבן שלי בכיתה ד' אומר שלכולם יש. מה עונים?"), ("a", "שלושה משפטים שעובדים, ומה אומר המחקר. 20 שניות קריאה ↓"),
        ("q", "איזה טלפון בסיסי כדאי?"), ("a", "שלושה מכשירים שבדקנו, החל מ-172 ₪. הנה קוד הקופון להנחה"),
        ("q", "מתי ההרצאה?"), ("a", "אשלח לך תזכורת יום לפני. רוצה שמתנדב יתאם איתך הגעה?")]
chat = "".join(f'<p class="bub {k} fx pop" style="--d:{.7 + i * .55:.2f}s">{t}</p>' for i, (k, t) in enumerate(CHAT))
slide(f'''
<div class="pad split">
  <div class="txt">
    <p class="kicker fx up">ערוץ חדש &nbsp;{stamp("רעיון לפיתוח")}</p>
    <h2 class="fx up" style="--d:.15s">צ'אטבוט בוואטסאפ: <span class="hl">תשובה לכל הורה, בכל שעה</span></h2>
    <ul class="points">
      <li class="fx up" style="--d:.5s">עונה <b>רק מתוך החומר של הקמפיין,</b> ועם מקור</li>
      <li class="fx up" style="--d:.7s">שאלה קשה עוברת <b>למתנדב אנושי</b></li>
      <li class="fx up" style="--d:.9s">שולח <b>תזכורות</b> להרצאה ולחתימה</li>
      <li class="fx up" style="--d:1.1s">מראה לנו <b>מה באמת מטריד</b> את ההורים</li>
    </ul>
    <p class="src fx up" style="--d:1.4s">את הבוט בונה ומפעיל צוות הקמפיין. השיחה משמאל היא המחשה.</p>
  </div>
  <div class="vis">
    <div class="phone chatphone fx pop" style="--d:.3s"><div class="screen">
      <div class="chathead">{mark(58)}<b>עוד קצת ילדות</b></div>
      <div class="chat">{chat}</div>
    </div></div>
  </div>
</div>''', key="chatbot")

# ------------------------------------------------------------------ resources that are not money
PEOPLE = [
    ("צוות נחשון של בני עקיבא", "כוח השטח: תולים, מחלקים ומפעילים את הילדים", "#4E9A1E", 7),
    ("הנהגת ההורים", "מובילה את המהלך, עם שגרירים בכל כיתה", "#0F2147", 6),
    ("יוצרי תוכן מהיישוב", "סרטונים, צילום ועריכה, בהתנדבות", "#DD3B40", 4),
    ("משפיעניות היישוב", "קול מוכר שמגיע לכל בית", "#F08A3C", 3),
    ("צוות בית הספר", "הדרך לכל הורה עוברת דרך הילדים והמחנכות", "#6B5AA6", 6),
    ("אנשי מקצוע מהיישוב", "רופאים, יועצות ואנשי הייטק: ידע, אתר וצ'אטבוט", "#55A7D9", 4),
]


def heads(n, c):
    return "".join(f'<i style="--c:{c};--i:{k}"></i>' for k in range(n))


ppl = "".join(f'<div class="crew paper fx up" style="--d:{.4 + i * .16:.2f}s"><i class="tape"></i><div class="heads">{heads(n, c)}</div><h3>{t}</h3><p>{d}</p></div>' for i, (t, d, c, n) in enumerate(PEOPLE))
slide(f'''
<div class="pad">
  <p class="kicker fx up">משאבים שאינם כסף</p>
  <h2 class="fx up" style="--d:.15s">המשאב הגדול שלנו הוא לא כסף. <span class="hl">הוא אנשים.</span></h2>
  <div class="crews">{ppl}</div>
  <p class="src fx up" style="--d:1.6s">הפקת הסרטונים, בניית האתר והתפעול נעשים בהתנדבות. לכן התקציב קטן.</p>
</div>''', key="people")

# ------------------------------------------------------------------ the multi-year view
grades = "".join(f'<div class="grade{" hot" if g == "ה" else ""} fx up" style="--d:{1.0 + i * .12:.2f}s;--h:{70 + i * 34}px"><b>{g}\'</b></div>' for i, g in enumerate("אבגדהו"))
slide(f'''
<div class="pad">
  <p class="kicker fx up">ראייה רב-שנתית</p>
  <h2 class="fx up" style="--d:.15s">זה לא מבצע חד-פעמי. <span class="hl">זה הרגל של יישוב.</span></h2>
  <div class="years">
    <div class="paper year fx up" style="--d:.4s"><i class="tape"></i><p class="when">השנה</p><h3>קמפיין מלא</h3><p>סרטונים, הרצאה ואמנה. המאמץ ממוקד בשכבות שבהן הכי אפקטיבי להשפיע.</p></div>
    <div class="paper year fx up" style="--d:.6s"><i class="tape"></i><p class="when">בכל שנה</p><h3>סבב קצר וקל</h3><p>שכבה חדשה מצטרפת לאמנה, ערב הורים אחד, ורענון של הסרטונים.</p></div>
    <div class="paper year hot fx up" style="--d:.8s"><i class="tape"></i><p class="when">הרגע הקריטי</p><h3>לפני הקנייה</h3><p>למשל בכיתה ה'. שם מתקבלת ההחלטה, ושם מרכזים את המאמץ בכל שנה.</p></div>
    <div class="ladder" aria-label="המחשה: השכבות מא' עד ו', עם הדגשה של כיתה ה'">
      <div class="steps">{grades}<span class="finish fx pop" style="--d:2s">{mark(96)}<small>סוף ו'</small></span></div>
      <p class="src center">המחשה. {stamp("פתוח: באילו שכבות מתמקדים")}</p>
    </div>
  </div>
</div>''', key="years")
# ------------------------------------------------------------------ the harms: an overview and two detail slides
# HARMS holds only findings checked against the paper (see research/harms-evidence.md). Each entry: statement, source line.
HARMS = json.load(open(os.path.join(HERE, "harms.json"), encoding="utf-8")) if os.path.exists(os.path.join(HERE, "harms.json")) else None
FAM_ICON = {
    "social": '<svg viewBox="0 0 60 60" width="60"><circle cx="20" cy="22" r="10" fill="#F08A3C"/><circle cx="42" cy="22" r="10" fill="#6B5AA6"/><path d="M4 52 q16 -26 32 0z" fill="#F08A3C"/><path d="M26 52 q16 -26 32 0z" fill="#6B5AA6"/></svg>',
    "cognitive": '<svg viewBox="0 0 60 60" width="60"><path d="M30 6 a18 18 0 0 1 10 33 v9 h-20 v-9 a18 18 0 0 1 10 -33z" fill="#FECC0C" stroke="#0F2147" stroke-width="3"/><path d="M23 54 h14" stroke="#0F2147" stroke-width="4" stroke-linecap="round"/></svg>',
    "emotional": '<svg viewBox="0 0 60 60" width="60"><path d="M30 52 C6 34 8 12 22 12 c5 0 8 4 8 7 c0 -3 3 -7 8 -7 c14 0 16 22 -8 40z" fill="#DD3B40"/><path d="M26 22 l6 8 l-6 6 l5 8" fill="none" stroke="#FFFDF5" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "body": '<svg viewBox="0 0 60 60" width="60"><path d="M44 8 a22 22 0 1 0 8 34 a18 18 0 0 1 -8 -34z" fill="#0F2147"/><circle cx="20" cy="18" r="3" fill="#FECC0C"/><circle cx="12" cy="32" r="2" fill="#FECC0C"/></svg>',
}
if HARMS:
    fam = {f["key"]: f for f in HARMS["families"]}
    over = "".join(f'<div class="hcard paper fx up" style="--d:{.5 + i * .18:.2f}s"><i class="tape"></i><span class="hic">{FAM_ICON[k]}</span><h3>{fam[k]["name"]}</h3><p>{fam[k]["summary"]}</p></div>' for i, k in enumerate(["social", "cognitive", "emotional", "body"]))
    slide(f"""
<div class="pad split">
  <div class="txt">
    <p class="kicker fx up">הבעיה · מה המחקר מצא</p>
    <h2 class="fx up" style="--d:.15s;font-size:64px">הנזק לא נגמר בשינה.<br><span class="hl">הוא נוגע בכל תחום בחיי הילד.</span></h2>
    <div class="hgrid">{over}</div>
  </div>
  <div class="vis">
    <div class="photo fx pop" style="--d:.3s"><i class="tape"></i><i class="tape t2"></i>
      <video data-auto muted loop playsinline preload="metadata" poster="media/night-poster.jpg" width="405" height="720" aria-label="קטע מפרק 1: ילד במיטה עם טלפון דולק">
        <source src="media/night.mp4" type="video/mp4"><source src="media/night.webm" type="video/webm"></video>
      <span class="cap">מתוך פרק 1 של הקמפיין</span>
    </div>
  </div>
</div>""", key="harms")

    def findings(k, d0):
        f = fam[k]
        rows = "".join(f'<div class="find fx up" style="--d:{d0 + j * .2:.2f}s"><p class="what">{x["text"]}</p><p class="src">{x["source"]}</p></div>' for j, x in enumerate(f["findings"]))
        return f'<div class="fam"><div class="famhead fx up" style="--d:{d0 - .2:.2f}s"><span class="hic">{FAM_ICON[k]}</span><h3>{f["name"]}</h3></div>{rows}</div>'

    for key, (a, b), title in [("harms2", ("social", "emotional"), HARMS["titles"][0]), ("harms3", ("cognitive", "body"), HARMS["titles"][1])]:
        slide(f"""
<div class="pad">
  <p class="kicker fx up">הבעיה · הנזקים המרכזיים</p>
  <h2 class="fx up" style="--d:.15s;font-size:66px">{title}</h2>
  <div class="fams">{findings(a, .5)}{findings(b, .7)}</div>
  <p class="src fx up" style="--d:2s">{HARMS["note"]}</p>
</div>""", key=key)

# NEW-SLIDES-END

# ------------------------------------------------------------------ the page
CSS = open(os.path.join(HERE, "deck.css"), encoding="utf-8").read()
JS = open(os.path.join(HERE, "deck.js"), encoding="utf-8").read()
DEFS = '''<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
<filter id="rough" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.03" numOctaves="2" seed="4"/><feDisplacementMap in="SourceGraphic" scale="5"/></filter>
<filter id="torn" x="-4%" y="-4%" width="108%" height="108%"><feTurbulence type="fractalNoise" baseFrequency="0.045" numOctaves="3" seed="11"/><feDisplacementMap in="SourceGraphic" scale="9"/></filter>
<filter id="wob" x="-6%" y="-20%" width="112%" height="140%"><feTurbulence type="fractalNoise" baseFrequency="0.02" numOctaves="1" seed="2"/><feDisplacementMap in="SourceGraphic" scale="4"/></filter>
</defs></svg>'''
ORDER = ["cover", "gate", "harms", "harms2", "harms3", "class", "lecture", "journey", "teasers", "guerrilla", "more", "hall", "pact", "logistics",
         "channels", "chatbot", "people", "research", "result", "years", "open", "budget", "ask", "thanks"]
missing = [k for k in ORDER if k not in SLIDES]
if missing:
    print("not built yet:", missing)
FRAMES = []
for n, key in enumerate([k for k in ORDER if k in SLIDES], 1):
    body, cls = SLIDES[key]
    foot = "" if "cover" in cls else f'<div class="foot"><span class="brandmark">{mark(54)}<b>עוד קצת ילדות</b></span><span class="pg">{n}</span></div>'
    FRAMES.append(f'<section class="frame{" on" if n == 1 else ""}" id="s{n}" data-key="{key}" aria-label="שקף {n}"><div class="slide {cls}">{body}{foot}</div></section>')
HUD = f'''<nav class="hud" aria-label="ניווט במצגת">
<button id="next" type="button" aria-label="השקף הבא">הבא</button>
<span id="count" aria-live="polite">1 / {len(FRAMES)}</span>
<button id="prev" type="button" aria-label="השקף הקודם">הקודם</button>
<button id="full" type="button" aria-label="מסך מלא">מסך מלא</button>
</nav><div class="bar" aria-hidden="true"><i id="prog"></i></div>'''
page = f'''<title>עוד קצת ילדות למזכירות</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Playpen+Sans+Hebrew:wght@500..800&family=Rubik:wght@400..700&display=swap">
<style>
{CSS}
</style>
{DEFS}
<main class="deck" id="deck">
{"".join(FRAMES)}
</main>
{HUD}
<script>
{JS}
</script>
'''
open(os.path.join(HERE, "deck.html"), "w", encoding="utf-8").write(page)
print("deck.html", len(page) // 1024, "KB,", len(FRAMES), "slides")
