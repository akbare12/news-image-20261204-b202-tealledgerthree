#!/usr/bin/env python3
"""Teal Ledger Three - Friday 4 December 2026 world news, one image.
Build-time renderer (PIL). The shipped main.py is stdlib-only and copies entry.png.
Geometry: timeline strip on top, ALSO ledger column left, masthead right,
pinned map centre, 13 ledger scene cards, ticker strip at the bottom."""
from PIL import Image, ImageDraw, ImageFont
import os

W = H = 1024
BG = (7, 46, 43); DARK = (4, 34, 32); PANEL = (13, 79, 73); CREAM = (246, 239, 221)
PAPER = (250, 245, 230); INK = (20, 48, 44); MUT = (96, 110, 102); AMBER = (232, 163, 61)
RED = (198, 69, 44); TEAL = (23, 128, 122); LAND = (217, 201, 163); LINE = (178, 166, 138)
F = "/usr/share/fonts/truetype/noto/"
def font(name, size): return ImageFont.truetype(F + name, size)
CB = "NotoSans-CondensedBold.ttf"; CR = "NotoSans-Condensed.ttf"
CM = "NotoSans-CondensedMedium.ttf"; CK = "NotoSans-CondensedBlack.ttf"
SB = "NotoSerif-CondensedBold.ttf"; SK = "NotoSerif-CondensedBlack.ttf"

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

def wrap(text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= width or not cur: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def text(x, y, s, fnt, fill, anchor="la"):
    d.text((x, y), s, font=fnt, fill=fill, anchor=anchor)

def para(x, y, s, fnt, fill, width, leading, max_lines=9):
    for ln in wrap(s, fnt, width)[:max_lines]:
        text(x, y, ln, fnt, fill); y += leading
    return y

def chip(x, y, s, bg, fg=CREAM, size=10):
    fnt = font(CB, size); w = d.textlength(s, font=fnt) + 10
    d.rounded_rectangle([x, y, x + w, y + size + 6], 3, fill=bg)
    text(x + 5, y + 2, s, fnt, fg)
    return x + w

# ---- 13 main stories: tag, headline, deck, scene motif, accent ----
MAIN = [
 ("INDONESIA · PAPUA", "62 dead in Papua + 2 Kendari = 64",
  "Police Fri: 69 injured, 11,111 displaced; Wamena 39 dead. Riots mainly 1-2 Dec. Reuters · AP", "mountain", RED),
 ("RUSSIA · NUCLEAR SITE", "5 workers die at Sarov arms plant",
  "Thu-night blast disclosed Fri: gunpowder charge, non-nuclear site, radiation normal. Reuters · AP", "factory", RED),
 ("UKRAINE · WAR", "Kyiv says it hit Sverdlov explosives plant",
  "Dzerzhinsk overnight to Fri; 53rd GRAU Arsenal also targeted, 2 plants damaged. Reuters · Ukraine GS", "drone", AMBER),
 ("GAZA · AID", "Displaced camps called 'disaster zones'",
  "Winter committee Fri urges move to higher ground. 22,500 flooded tents reported Thu. Anadolu · ANTARA", "tent", TEAL),
 ("IRAN · HORMUZ · CLAIM", "IRGC claims 3 tankers hit mines, ablaze",
  "Fri claim: 2 north of Khasab, 1 near Musandam. Unverified, no names or casualties. AP · Arab News", "ship", RED),
 ("RUSSIA · UK / FRANCE", "Transcript row: UK envoy calls it fake",
  "Amb. Casey at Russian MFA Fri; Paris summons Russian official. Call allegedly 16 Oct. Reuters · AP", "phone", TEAL),
 ("UNITED STATES · JOBS", "Payrolls fall 6,000 in November",
  "Vs +90,000 expected; jobless 4.1% to 4.0% as workforce shrank. Oct revised +144,000. Reuters · BLS", "chart", RED),
 ("INDIA · RATES", "RBI hikes repo rate 50bp to 6.00%",
  "MPC votes 5-1 Fri; Oct retail inflation 6.09%, above 6% cap. Calibrated tightening. RBI · Reuters", "bank", AMBER),
 ("MARKETS · CRYPTO", "Bitcoin tests $50,000, near $51,100",
  "Lowest since Aug 2024 in Fri snapshot; US spot ETFs lost $715.6m Thu. CoinDesk · Reuters", "coin", AMBER),
 ("TECH · OPENAI", "OpenAI revenue ~$50bn, flat 2 months",
  "WSJ Fri: year to Nov, ~20% below Q4 target; Nvidia down ~4% early. WSJ · Investopedia", "chip", TEAL),
 ("SOUTH KOREA · COURTS", "Yoon sentence cut from 30 to 23 years",
  "Seoul appeal Fri in N.Korea drone case; Kim Yong-hyun 23y, Yeo In-hyung 10y. Reuters · Yonhap", "gavel", TEAL),
 ("NORTH KOREA · SUBMARINE", "8,700t nuclear sub 'final stage'",
  "S.Korea intel disclosed Fri: exterior near complete; reactor, launch unclear. Reuters · Yonhap", "sub", RED),
 ("SAUDI ARABIA · HOUTHI", "Saudi intercepts Houthi cruise missile",
  "Toward Riyadh Fri, second night running. Four hurt by debris was Thu. Al Jazeera · SPA", "missile", AMBER),
]

# ---- ALSO 14-41: one ledger line each, sources kept ----
ALSO = [
 "OECD lifts world growth to 3.2% in 2026, 3.3% in 2027-28, out Fri — OECD·Reuters",
 "EU anti-subsidy duties: China tyres 23.89-24.01%, thermal paper 28.8-70.5%, 5 yrs — Reuters·MLex",
 "Mercosur leaders meet Montevideo amid Milei-Lula tension, trade row — Reuters·CNA",
 "Abby Choi ex-husband + 2 ex-in-laws guilty in HK, life in prison — AP·BBC",
 "Ethiopia parliament: amended constitution effective 8 Dec; passed Thu — Abay/Fana·EBC",
 "France+UK lead Paris talks, ~40 states, on Russia 'shadow fleet' — Reuters·Le Monde",
 "Estonia FM: would close Baltic Sea to Russia if it attacks EU/NATO — RND·DW",
 "Kyiv day of mourning Fri; power sometimes 700MW of 1,600MW needed — Reuters·SRN",
 "Bodies of 4 Syrian officers reach Damascus; died Thu in Saudi — SANA·MEE",
 "Trump: Putin not expected at Florida G20 14-15 Dec, Russia sends senior official — AP·NYP",
 "John Bolton sentencing Fri 09:30 EST; prosecutors seek 5 yrs + $2.25m — Reuters·AP",
 "Japan weighs 5-yr defence budget ~¥70tn ($439bn) vs ¥43tn plan; undecided — Reuters",
 "France to back Tesla assisted-driving approval in EU; vote 15 Dec — Reuters",
 "6 EU public banks plan defence infra funds of at least €500m, due 2027 — Reuters·Euronext",
 "Tesla sends assisted-driving upgrade to some China models Fri — Reuters·CarNewsChina",
 "Kioxia files for US listing, buyback up to 25% for ¥2.2tn Fri — Reuters·Morningstar",
 "AirAsia carbon surcharge RM2-RM15 on intl flights from 15 Jan — Reuters·AFP",
 "Sensex closes +429.57 (+0.52%) at 83,796.94; Nifty +50.40 to 25,698.90 — HBL·TradeBrains",
 "Europe opens lower Fri: STOXX 600 -0.25% to 654.91 at 08:00 GMT — Reuters·Sharecast",
 "Brent ~$93, gold ~$3,735/oz in Fri snapshot on US-Iran tension — Moneycontrol·HBL",
 "Verstappen fastest Abu Dhabi FP1 Fri, 1:26.381; Leclerc +0.254, Hamilton +0.292 — BBC·F1i",
 "Real Madrid extend captain Fede Valverde to 30 June 2031 Fri — Real Madrid·Reuters",
 "Andhra chase 204/5, beat Punjab 203/8 by 5 wkts, first SMAT final — IANS·UniqueScores",
 "KL Rahul replaces Shreyas Iyer as India ODI vice-captain vs Sri Lanka — Reuters·ESPNcricinfo",
 "Captain Amarinder Singh quits BJP, rejoins Congress after 5 years — HBL·Devdiscourse",
 "Kenyan mother Esther Wanja Muthoni home Fri after Saudi flogging verdict voided 28 Nov — People Daily",
 "M5.3 quake 12:47 UTC Fri, 113km NW of Lata, Solomon Is., 10km deep — USGS",
 "Baroda beat Vidarbha by 7 wkts, 167/3 chasing 162; final vs Andhra Sun — Hollywoodbets",
]
assert len(MAIN) == 13 and len(ALSO) == 28

# ---- mini scene painter: one motif per main card ----
SKY = [(196, 220, 214), (240, 214, 180), (198, 214, 232), (226, 232, 205),
       (170, 205, 220), (232, 222, 198), (240, 205, 190), (205, 228, 200),
       (245, 226, 180), (200, 215, 235), (228, 218, 205), (175, 205, 215), (242, 218, 190)]
def scene(idx, motif, x, y, w, h, accent):
    d.rectangle([x, y, x + w, y + h], fill=SKY[idx % len(SKY)])
    g = y + h - 7  # ground line
    d.rectangle([x, g, x + w, y + h], fill=(120, 140, 120))
    cx, cy = x + w // 2, y + h // 2
    if motif == "mountain":
        d.polygon([(x+8,g),(x+52,y+6),(x+96,g)], fill=(70,110,95))
        d.polygon([(x+70,g),(x+118,y+12),(x+w-10,g)], fill=(52,92,80))
        for tx in (x+28, x+58, x+92, x+126):
            d.polygon([(tx,g),(tx+9,g-13),(tx+18,g)], fill=CREAM, outline=INK)
    elif motif == "factory":
        d.rectangle([x+22,g-24,x+92,g], fill=(150,130,110), outline=INK)
        d.rectangle([x+100,g-34,x+112,g], fill=(120,105,90), outline=INK)
        d.polygon([(cx+18,y+4),(cx+30,y+18),(cx+44,y+10),(cx+38,y+26),(cx+22,y+24)], fill=RED)
        d.ellipse([cx+24,y+8,cx+40,y+24], fill=AMBER)
    elif motif == "drone":
        d.rectangle([x+18,g-20,x+86,g], fill=(140,140,150), outline=INK)
        dx, dy = x+w-52, y+13
        d.ellipse([dx-14,dy-4,dx+14,dy+6], fill=INK)
        for sx in (-20, 20):
            d.line([dx,dy,dx+sx,dy-6], fill=INK, width=2)
            d.line([dx+sx-9,dy-8,dx+sx+9,dy-8], fill=INK, width=2)
        d.line([dx-6,dy+6,x+70,g-18], fill=RED, width=2)
    elif motif == "tent":
        d.rectangle([x,g-9,x+w,y+h], fill=(90,150,180))
        for tx in (x+16, x+58, x+100):
            d.polygon([(tx,g-6),(tx+17,g-26),(tx+34,g-6)], fill=CREAM, outline=INK)
        for wx in range(x+8, x+w-16, 26):
            d.arc([wx,g-4,wx+18,g+6], 180, 360, fill=CREAM, width=2)
    elif motif == "ship":
        d.rectangle([x,g-12,x+w,y+h], fill=(60,120,160))
        d.polygon([(x+24,g-12),(x+36,g-24),(x+w-36,g-24),(x+w-22,g-12)], fill=(70,70,80))
        d.rectangle([x+52,g-32,x+104,g-24], fill=RED)
        d.polygon([(cx,y+3),(cx+12,y+16),(cx+2,y+24),(cx-12,y+14)], fill=AMBER)
        d.ellipse([cx-5,y+8,cx+7,y+20], fill=RED)
    elif motif == "phone":
        d.rounded_rectangle([cx-58,y+6,cx-6,y+26], 6, fill=CREAM, outline=INK)
        d.polygon([(cx-20,y+26),(cx-14,y+34),(cx-6,y+26)], fill=CREAM, outline=INK)
        for i in range(2): d.line([cx-50,y+12+i*7,cx-14,y+12+i*7], fill=MUT, width=2)
        d.line([cx-50,y+12,cx-14,y+19], fill=RED, width=3)
        d.rounded_rectangle([cx+2,y+14,cx+56,g], 6, fill=AMBER, outline=INK)
        text(cx+29, y+17, "FAKE?", font(CK, 13), DARK, anchor="ma")
    elif motif == "chart":
        for i, bh in enumerate((26, 22, 17, 10)):
            bx = x + 26 + i * 34
            d.rectangle([bx, g-bh, bx+22, g], fill=TEAL if i < 3 else RED)
        d.line([x+20,y+8,x+w-24,g-12], fill=RED, width=3)
        d.polygon([(x+w-24,g-12),(x+w-38,g-14),(x+w-28,g-24)], fill=RED)
    elif motif == "bank":
        d.polygon([(cx-52,y+16),(cx,y+4),(cx+52,y+16)], fill=(150,130,95), outline=INK)
        for i in range(5):
            bx = cx - 44 + i * 20
            d.rectangle([bx, y+18, bx+9, g-4], fill=CREAM, outline=INK)
        d.rectangle([cx-54,g-4,cx+54,g], fill=(150,130,95))
        text(cx, y+13, "%", font(CK, 15), RED, anchor="ma")
    elif motif == "coin":
        d.ellipse([cx-58,y+4,cx-16,g], fill=AMBER, outline=(160,105,20), width=3)
        text(cx-37, y+9, "B", font(CK, 26), (120,75,10), anchor="ma")
        d.line([cx+2,g-6,cx+24,y+16,cx+40,g-14,cx+62,y+8], fill=RED, width=3)
    elif motif == "chip":
        d.rounded_rectangle([cx-26,y+7,cx+26,g-3], 4, fill=(40,70,90), outline=INK)
        d.rectangle([cx-13,y+15,cx+13,g-11], fill=TEAL)
        for i in range(4):
            px = cx - 19 + i * 12
            d.line([px,y+7,px,y+1], fill=INK, width=2); d.line([px,g-3,px,g+3], fill=INK, width=2)
        text(cx, y+15, "AI", font(CK, 14), CREAM, anchor="ma")
    elif motif == "gavel":
        d.rectangle([x+20,g-8,x+w-20,g], fill=(130,95,60))
        d.line([cx-34,g-12,cx+22,y+10], fill=(110,75,45), width=6)
        d.rounded_rectangle([cx+8,y+2,cx+48,y+18], 4, fill=(150,105,60), outline=INK)
        for i in range(3):
            bx = x + 30 + i * 44
            d.rectangle([bx, y+8, bx+10, g-8], fill=(200,190,170), outline=MUT)
    elif motif == "sub":
        d.rectangle([x,g-14,x+w,y+h], fill=(45,95,140))
        d.rounded_rectangle([x+18,g-26,x+w-24,g-10], 9, fill=(55,65,75))
        d.rectangle([cx-8,g-36,cx+16,g-24], fill=(55,65,75))
        d.polygon([(x+w-24,g-26),(x+w-8,g-32),(x+w-8,g-12),(x+w-24,g-12)], fill=(55,65,75))
        for i in range(5):
            px = x + 38 + i * 24
            d.ellipse([px,g-21,px+7,g-14], fill=AMBER)
    elif motif == "missile":
        d.arc([x+16,y-16,x+w-16,g+26], 180, 330, fill=TEAL, width=4)
        d.line([x+30,g,x+86,y+12], fill=RED, width=4)
        d.polygon([(x+86,y+12),(x+72,y+10),(x+80,y+24)], fill=RED)
        d.polygon([(cx+16,y+4),(cx+30,y+16),(cx+14,y+24),(cx+2,y+14)], fill=AMBER)
        for bx in (x+34, x+58, x+118):
            d.rectangle([bx,g-16,bx+18,g], fill=(190,175,150), outline=MUT)

# ---- simplified world map polygons (lon, lat) ----
LANDS = [
 [(-168,66),(-140,70),(-125,72),(-110,68),(-95,70),(-85,66),(-80,73),(-70,62),(-65,50),(-70,44),(-74,40),(-76,35),(-80,32),(-81,26),(-84,30),(-89,30),(-94,29),(-97,26),(-97,22),(-94,18),(-90,21),(-87,21),(-88,16),(-83,9),(-79,9),(-77,4),(-80,-3),(-81,-6),(-77,-12),(-70,-18),(-70,-30),(-72,-40),(-74,-50),(-69,-55),(-66,-55),(-68,-47),(-65,-41),(-62,-39),(-58,-34),(-52,-33),(-48,-28),(-41,-23),(-39,-13),(-35,-8),(-44,-3),(-50,0),(-53,5),(-60,8),(-68,11),(-72,12),(-77,7),(-83,15),(-87,16),(-92,15),(-97,16),(-102,18),(-105,20),(-110,24),(-114,29),(-117,33),(-122,37),(-124,46),(-130,55),(-145,60),(-158,58),(-165,60)],
 [(-17,15),(-10,31),(0,36),(10,37),(11,34),(20,32),(30,31),(34,28),(38,22),(40,15),(43,12),(48,11),(51,12),(48,5),(42,-2),(40,-10),(36,-20),(33,-27),(28,-33),(20,-35),(17,-32),(14,-22),(12,-15),(13,-5),(9,4),(4,6),(-2,5),(-8,5),(-13,8),(-17,12)],
 [(-9,43),(-2,49),(0,51),(5,53),(8,55),(8,57),(12,56),(18,56),(21,60),(25,66),(30,70),(40,68),(55,68),(70,72),(90,75),(110,74),(130,72),(150,70),(170,67),(178,65),(162,60),(157,52),(142,50),(141,45),(135,35),(129,33),(122,31),(120,25),(110,20),(108,12),(104,8),(100,6),(98,10),(94,17),(91,22),(88,22),(80,15),(77,8),(72,20),(66,25),(61,25),(57,27),(52,26),(50,29),(48,30),(43,12),(39,21),(35,28),(34,31),(36,36),(30,36),(27,37),(23,36),(19,40),(12,44),(7,44),(3,43),(0,39),(-2,37),(-6,36),(-9,37),(-9,43)],
 [(113,-22),(114,-32),(118,-35),(124,-33),(130,-32),(136,-35),(140,-38),(145,-38),(150,-37),(153,-30),(153,-25),(151,-20),(146,-19),(143,-15),(142,-11),(141,-13),(136,-12),(132,-11),(126,-14),(122,-17),(117,-20)],
 [(95,5),(100,0),(104,-3),(110,-6),(115,-8),(120,-9),(126,-8),(131,-3),(136,-2),(141,-3),(146,-6),(150,-9),(147,-9),(142,-8),(137,-7),(132,-4),(126,-1),(120,1),(114,3),(108,6),(102,5)],
 [(129,33),(133,34),(137,35),(140,36),(141,40),(142,44),(140,44),(139,38),(136,35),(131,33)],
 [(-45,60),(-40,63),(-32,68),(-22,70),(-20,76),(-30,80),(-45,80),(-55,76),(-54,68),(-52,62)],
]
PINS = [(138,-4),(40,58),(54,50),(30,29),(59,24),(-3,52),(-98,39),(78,21),(-32,14),(-122,37),(124,33),(133,42),(43,20)]

# ================= TIMELINE STRIP (top) =================
d.rectangle([0, 0, W, 46], fill=DARK)
text(10, 5, "FRI 4 DEC · DAY TIMELINE", font(CK, 15), AMBER)
ticks = [("08:00 GMT", "STOXX -0.25%"), ("09:30 EST", "Bolton hearing"),
         ("12:47 UTC", "M5.3 Solomons"), ("FP1", "Verstappen 1:26.381"),
         ("RBI", "+50bp to 6.00%"), ("US JOBS", "payrolls -6,000"),
         ("SEOUL", "Yoon 30y to 23y"), ("NIGHT", "Saudi intercept")]
tx = 196
d.line([tx, 30, W - 12, 30], fill=TEAL, width=2)
step = (W - 12 - tx) // len(ticks)
for i, (a, b) in enumerate(ticks):
    x = tx + i * step + 4
    d.ellipse([x + 3, 26, x + 11, 34], fill=AMBER if i % 2 == 0 else RED)
    text(x, 3, a, font(CB, 11), CREAM)
    text(x, 15, b, font(CR, 10), (170, 205, 198))

# ================= ALSO LEDGER COLUMN (left) =================
d.rectangle([8, 52, 252, 944], fill=PANEL)
d.rectangle([8, 52, 252, 84], fill=AMBER)
text(16, 56, "ALSO TODAY", font(CK, 19), DARK)
text(244, 60, "14-41", font(CB, 14), DARK, anchor="ra")
ay = 88
for i, s in enumerate(ALSO):
    n = 14 + i
    d.ellipse([14, ay + 1, 14 + 21, ay + 16], fill=TEAL if i % 2 == 0 else AMBER)
    text(24, ay + 2, str(n), font(CB, 10), CREAM, anchor="ma")
    lines = wrap(s, font(CR, 11), 204)[:3]
    for j, ln in enumerate(lines):
        text(40, ay + j * 10, ln, font(CR, 11), CREAM)
    ay += 30
    if i < 27: d.line([14, ay - 3, 246, ay - 3], fill=TEAL, width=1)

# ================= MASTHEAD (right) =================
text(1016, 50, "THE TEAL LEDGER · WORLD NEWS IN ONE IMAGE", font(CB, 14), AMBER, anchor="ra")
text(1016, 66, "FRIDAY", font(SK, 62), CREAM, anchor="ra")
text(1016, 128, "4 DECEMBER 2026", font(CK, 34), AMBER, anchor="ra")
chip(262, 58, "41 STORIES", RED, size=13)
chip(262, 86, "13 SCENES", TEAL, size=13)
chip(262, 114, "6 CONTINENTS", (90, 90, 140), size=13)
para(262, 140, "Every number sourced. Claims labelled CLAIM. "
     "Thursday stories kept out - see DATE CHECK.", font(CM, 12), (190, 220, 212), 330, 14)

# ================= PINNED MAP (centre) =================
MX, MY, MW, MH = 260, 174, 756, 182
d.rectangle([MX, MY, MX + MW, MY + MH], fill=PANEL)
d.rectangle([MX, MY, MX + MW, MY + 20], fill=DARK)
text(MX + 8, MY + 3, "WHERE IT HAPPENED - 13 PINS", font(CK, 13), CREAM)
text(MX + MW - 8, MY + 4, "pins match card numbers", font(CR, 11), (170, 205, 198), anchor="ra")
def proj(lon, lat):
    return (MX + 8 + (lon + 180) / 360 * (MW - 16),
            MY + 24 + (78 - lat) / 138 * (MH - 48))
for poly in LANDS:
    d.polygon([proj(lon, lat) for lon, lat in poly], fill=LAND, outline=(150, 135, 100))
for i, (lon, lat) in enumerate(PINS):
    px, py = proj(lon, lat)
    d.ellipse([px - 9, py - 9, px + 9, py + 9], fill=RED if i % 3 == 0 else AMBER, outline=CREAM, width=2)
    text(px, py - 6, str(i + 1), font(CK, 11), CREAM, anchor="ma")
text(MX + 8, MY + MH - 17,
     "1 Papua  2 Sarov  3 Dzerzhinsk  4 Gaza  5 Hormuz  6 London-Paris  7 USA  "
     "8 India  9 Bitcoin  10 OpenAI  11 Seoul  12 N.Korea  13 Riyadh",
     font(CB, 11), CREAM)

# ================= LEDGER SCENE CARDS (13) =================
GX, GY, GW, GH = 260, 362, 756, 582
COLS, ROWS, GAP = 4, 4, 6
CW = (GW - GAP * (COLS - 1)) // COLS
CH = (GH - GAP * (ROWS - 1)) // ROWS
for i, (tag, head, deck, motif, accent) in enumerate(MAIN):
    cx = GX + (i % COLS) * (CW + GAP); cy = GY + (i // COLS) * (CH + GAP)
    d.rectangle([cx, cy, cx + CW, cy + CH], fill=PAPER)
    scene(i, motif, cx, cy, CW, 42, accent)
    d.ellipse([cx + 5, cy + 5, cx + 29, cy + 29], fill=RED, outline=CREAM, width=2)
    text(cx + 17, cy + 8, str(i + 1), font(CK, 14), CREAM, anchor="ma")
    text(cx + CW - 5, cy + 44, tag, font(CK, 10), accent, anchor="ra")
    hy = para(cx + 6, cy + 57, head, font(CB, 15), INK, CW - 12, 15, max_lines=3)
    para(cx + 6, hy + 1, deck, font(CR, 11), (60, 75, 70), CW - 12, 11, max_lines=4)

def cell(idx, title, body, head_bg):
    cx = GX + (idx % COLS) * (CW + GAP); cy = GY + (idx // COLS) * (CH + GAP)
    d.rectangle([cx, cy, cx + CW, cy + CH], fill=(255, 248, 225))
    d.rectangle([cx, cy, cx + CW, cy + 24], fill=head_bg)
    text(cx + 6, cy + 4, title, font(CK, 13), CREAM)
    para(cx + 6, cy + 28, body, font(CR, 11), INK, CW - 12, 11, max_lines=10)

cell(13, "DATE CHECK",
     "NOT Friday, excluded: Kyiv mall attack, Nepal 3,915 missing, WMO El Nino "
     "warning, Kim Jong Un leaves China, UBS billionaires, Europa Clipper, "
     "1-tanker Hormuz claim - all Thu 3 Dec. Papua riots 1-2 Dec, toll given Fri.",
     RED)
cell(14, "FRIDAY IN NUMBERS",
     "64 Papua+Kendari dead = 62+2 · 69 hurt · 11,111 displaced · -6,000 US "
     "payrolls · 6.00% RBI repo · $51,100 Bitcoin · ~$50bn OpenAI · 23y Yoon · "
     "8,700t N.Korea sub · 1:26.381 Verstappen FP1.",
     TEAL)
cell(15, "HOW TO READ THIS",
     "Cards 1-13 are the day's leads, ALSO 14-41 the rest: 41 stories, each "
     "with its sources on the card. CLAIM means unverified. Dates inside a "
     "card are the event's own date, never dressed up as Friday.",
     (90, 90, 140))

# ================= TICKER STRIP (bottom) =================
d.rectangle([0, 950, W, 988], fill=DARK)
d.rectangle([0, 950, W, 954], fill=AMBER)
text(10, 957, "TICKER", font(CK, 15), AMBER)
ticker = ("BTC ~$51,100 (tests $50k)  ·  BRENT ~$93  ·  GOLD ~$3,735/oz  ·  "
          "SENSEX 83,796.94 +0.52%  ·  NIFTY 25,698.90  ·  STOXX 600 654.91 -0.25%  ·  "
          "RBI REPO 6.00%  ·  US PAYROLLS -6,000  ·  OECD 2026 GROWTH 3.2%")
para(84, 956, ticker, font(CB, 14), CREAM, W - 94, 16, max_lines=2)

# ================= FOOTER =================
text(10, 994, "Friday 4 December 2026 · 41 stories · 13 scenes · sources on every card: "
     "Reuters AP BLS RBI WSJ CoinDesk Yonhap Al Jazeera Anadolu USGS BBC + more",
     font(CB, 12), CREAM)
text(1014, 994, "Teal Ledger Three", font(CB, 12), AMBER, anchor="ra")

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, optimize=True)
print("wrote", out, os.path.getsize(out), "bytes")
