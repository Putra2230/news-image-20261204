# gen.py — draws poster.png for make.fun news-image-20261204.
# Fresh code written 5 Dec 2026 (Asia/Jakarta) by the build agent.
# Renders a 1024x1024 newspaper front page summing up Friday 4 December 2026.
# Run: python3 gen.py  (writes poster.png next to this file)
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1024, 1024

PAPER = (246, 241, 229)
INK = (26, 35, 64)
RED = (185, 28, 28)
RED_DK = (140, 20, 20)
TEAL = (14, 116, 144)
GOLD = (180, 83, 9)
GREEN = (22, 101, 52)
CARD = (255, 253, 246)
GREY = (90, 96, 110)
LINE = (26, 35, 64)

def _font(names, size):
    for n in names:
        for base in ("/usr/share/fonts/truetype/dejavu/", "/usr/share/fonts/truetype/liberation/"):
            p = base + n
            if os.path.exists(p):
                try:
                    return ImageFont.truetype(p, size)
                except Exception:
                    pass
    return ImageFont.load_default()

def F_SERIF_B(s): return _font(["DejaVuSerif-Bold.ttf", "LiberationSerif-Bold.ttf"], s)
def F_SERIF(s): return _font(["DejaVuSerif.ttf", "LiberationSerif-Regular.ttf"], s)
def F_SERIF_I(s): return _font(["DejaVuSerif-Italic.ttf", "LiberationSerif-Italic.ttf"], s)
def F_SANS(s): return _font(["DejaVuSans.ttf", "LiberationSans-Regular.ttf"], s)
def F_SANS_B(s): return _font(["DejaVuSans-Bold.ttf", "LiberationSans-Bold.ttf"], s)

def wrap(d, text, font, maxw):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def text(d, x, y, s, font, fill=INK, anchor="la"):
    d.text((x, y), s, font=font, fill=fill, anchor=anchor)

# ---------------------------------------------------------------- stories
# n: number, region, place, cat, tag, title, body, src, art, lon/lat for map pins
# tag: OFFICIAL = on the record, REPORTED = wires/outlets, CLAIM = one side, unverified
STORIES = [
 dict(n=1, region="NORTH AMERICA", place="NEW YORK", cat="MARKETS",
      tag="OFFICIAL", title="Wall Street sinks as jobs miss and AI doubts hit",
      body="Dow −0.77%, S&P −1.47%, Nasdaq −2.37% as payrolls fell 6,000, far below the 90,000 expected.",
      src="Yahoo Finance · BLS", art="money", lon=-74, lat=40),
 dict(n=2, region="EUROPE", place="KYIV", cat="WAR",
      tag="REPORTED", title="Ukraine says 37 towns retaken in 10-month push",
      body="Kyiv says the 10-month push retook 875 sq km; Russia struck the capital the same night, killing 2.",
      src="ISW · Reuters", art="shield", lon=30, lat=50),
 dict(n=3, region="MIDDLE EAST", place="GAZA", cat="CRISIS",
      tag="OFFICIAL", title="Gaza floods swamp camps; UN chief pleads for aid",
      body="Rain floods 67 displacement sites, hitting 5,000 families; 200,000 children live at extreme flood risk.",
      src="Al Jazeera · UN", art="crowd", lon=34, lat=31),
 dict(n=4, region="NORTH AMERICA", place="PHOENIX", cat="TECH",
      tag="REPORTED", title="TSMC breaks ground in Arizona",
      body="Trump attends the groundbreaking.",
      src="Reuters · TechCrunch", art="chip", lon=-112, lat=33),
 dict(n=5, region="EAST ASIA", place="SEOUL", cat="POLITICS",
      tag="OFFICIAL", title="Yoon jail term cut to 23 years",
      body="Sentence cut over a drone flight.",
      src="Yonhap · Al Jazeera", art="court", lon=127, lat=37),
 dict(n=6, region="EAST ASIA", place="TOKYO", cat="DEFENCE",
      tag="REPORTED", title="Japan weighs ¥70trn defence plan",
      body="Up from ¥43trn; funding undecided.",
      src="Reuters", art="shield", lon=139, lat=35),
 dict(n=7, region="SOUTH ASIA", place="MUMBAI", cat="ECONOMY",
      tag="OFFICIAL", title="India hikes rates by 50 bps",
      body="Repo rate to 6.00% as inflation tops 6%; bigger than expected.",
      src="Reuters · The Hindu", art="money", lon=72, lat=19),
 dict(n=8, region="EUROPE", place="SAROV, RUSSIA", cat="ACCIDENT",
      tag="REPORTED", title="Five killed in nuclear lab blast",
      body="A powder charge detonated.",
      src="Reuters · CNN", art="drone", lon=43, lat=54),
 dict(n=9, region="OCEANIA", place="SYDNEY", cat="DATA",
      tag="REPORTED", title="Woolworths breach hits 14m",
      body="No bank details were taken.",
      src="ABC · The Register", art="lock", lon=151, lat=-33),
 dict(n=10, region="NORTH AMERICA", place="DALLAS", cat="SPORT",
      tag="REPORTED", title="Wembanyama's 40 lifts Spurs on",
      body="Spurs win 129-122; Flagg hits 38.",
      src="Reuters · AP", art="globe", lon=-96, lat=32),
 dict(n=11, region="NORTH AMERICA", place="CAPE CANAVERAL", cat="SPACE",
      tag="OFFICIAL", title="CHORUS radar satellites launch",
      body="Booster lands back onshore.",
      src="Spaceflight Now", art="plane", lon=-80, lat=28),
 dict(n=12, region="NORTH AMERICA", place="MEXICO CITY", cat="CRIME",
      tag="OFFICIAL", title="Mexico arrests 13 officials",
      body="Four sitting mayors among those held in the State of Mexico.",
      src="The Straits Times", art="court", lon=-99, lat=19),
 dict(n=13, region="SOUTH ASIA", place="NEW DELHI", cat="AVIATION",
      tag="OFFICIAL", title="SpiceJet grounds all flights",
      body="Cash crisis halts scheduled flights 5–10 Dec; charters fly on.",
      src="Indian media", art="plane", lon=77, lat=28),
]

ALSO = [
 ("San Francisco", "OpenAI revenue lags Q4 target, WSJ reports"),
 ("New York", "Oracle falls 9.44% to $97.52, lowest since May 2023"),
 ("Philadelphia", "Chip index SOX drops 6.40%; Broadcom −7.82%"),
 ("Seoul", "Kospi sinks 5.01%, ending six straight gains"),
 ("Tokyo", "SoftBank swings from +15% to a sharp fall"),
 ("New York", "Strategy's Bitcoin paper loss passes $20bn"),
 ("Washington", "Treasury yields fall; Fed decision due 9 Dec"),
 ("London", "Gold rises to $3,817 as investors seek safety"),
 ("New York", "Oil falls: WTI $83.15, Brent $91.63 a barrel"),
 ("Worldwide", "Bitcoin falls below $50,000, first time in two years"),
 ("New York", "Nvidia admits 'material weaknesses' after late filing"),
 ("Brussels", "EU, E5, NATO and Kyiv press Russia to set a talks date"),
 ("Khan Younis", "Three Palestinians shot by Israeli fire in al-Mawasi"),
 ("West Bank", "Israel approves five new settler outposts; six cleared"),
 ("Daraa", "Israeli forces kill six gunmen near the Golan Heights"),
 ("Hormuz", "IRGC claims three tankers hit mines; claim unverified"),
 ("Beirut", "Hezbollah backers block airport road; 3 soldiers hurt"),
 ("Riyadh", "4 Syrian officers die at Saudi base; cause disputed"),
 ("Riyadh", "Saudi air defence says it downed a Houthi missile"),
 ("Washington", "Trump names UN envoy Waltz as press secretary"),
 ("Washington", "Trump undecided on second Epstein files bill"),
 ("Simi Valley", "Trump: US is 'running Venezuela' after January op"),
 ("Beijing", "China sidesteps GTA VI Taiwan-flag row online"),
 ("Beijing", "China plans wider free schooling, more school places"),
 ("Chandigarh", "Amarinder Singh quits BJP, rejoins Congress"),
 ("Bengaluru", "HAL naval helicopter completes its maiden flight"),
 ("Manila", "Sara Duterte testifies at her Senate impeachment trial"),
 ("Yangon", "Thousands march against ICJ genocide ruling"),
 ("Nyala", "Drone strike hits aid-group building; no one hurt"),
 ("Brasília", "Lula signs R$3bn lifeline for Brazilian airlines"),
 ("Islamabad", "Pakistan offers to host Iran–US talks"),
 ("New York", "UN Latin bloc presses for a new secretary-general"),
 ("Caracas", "González returns to Venezuela after 27 months away"),
 ("Seoul", "South Korea, US to hold nuclear talks 7–8 Dec"),
 ("Sydney", "Court rules Woolworths misled shoppers on discounts"),
 ("Atlanta", "Hawks rally past 76ers 107-98 in the NBA Cup"),
 ("Munich", "Bayern, Bologna and PSG all win in Europe"),
 ("Nagpur", "Andhra beat Punjab to reach the cricket final"),
 ("Pasadena", "Europa Clipper flies past Earth en route to Jupiter"),
 ("Tokyo", "Japan backs first-ever drug for Sjögren's disease"),
 ("Salt Lake City", "Iguana protein cuts dengue replication 10,000-fold"),
 ("Canberra", "Humans ferried live wallabies by sea 42,000 years ago"),
 ("Sydney", "Sydney braces for 39°C as first summer heatwave hits"),
 ("Fairhope", "Tornadoes hit Alabama and Mississippi in storm"),
 ("Los Angeles", "The Odyssey leads Critics Choice noms with a record 19"),
 ("Lucknow", "Cricketer Rinku Singh weds MP Priya Saroj"),
 ("Kyiv", "UN: 2,957 civilians killed in Ukraine in 10 months of 2026"),
]

STATS = [
 ("−2.37%", "Nasdaq's Friday\nfall"),
 ("−6,000", "US payrolls\nin November"),
 ("875 km²", "retaken by\nUkraine"),
 ("67", "Gaza sites\nflooded"),
 ("14m", "Woolworths\ncustomers hit"),
 ("−7.81%", "Nvidia's Friday\nfall"),
]

TIMELINE = [
 ("00:00", "Friday opens"),
 ("06:30", "Kospi −5.01%"),
 ("07:08", "Guterres on Gaza"),
 ("12:55", "CHORUS launch"),
 ("13:30", "US jobs: −6,000"),
 ("21:00", "Wall Street closes"),
]

REGIONS = [
 ("EAST ASIA", 8), ("SOUTHEAST ASIA", 2), ("SOUTH ASIA", 7), ("AFRICA", 1),
 ("LATIN AMERICA", 3), ("OCEANIA", 4), ("EUROPE", 5), ("MIDDLE EAST", 8),
 ("NORTH AMERICA", 19), ("GLOBAL", 3),
]

# ---------------------------------------------------------------- art
def art(d, kind, x, y, w, h):
    """Small pictogram drawn in code, inside box (x,y,w,h)."""
    cx, cy = x + w // 2, y + h // 2
    if kind == "chip":
        d.rectangle([x + w * .18, y + h * .22, x + w * .82, y + h * .78], fill=INK)
        d.rectangle([x + w * .34, y + h * .38, x + w * .66, y + h * .62], fill=TEAL)
        for i in range(3):
            yy = y + h * (.30 + i * .20)
            d.line([x + w * .02, yy, x + w * .18, yy], fill=INK, width=3)
            d.line([x + w * .82, yy, x + w * .98, yy], fill=INK, width=3)
    elif kind == "shield":
        d.polygon([(cx, y + 4), (x + w - 6, y + h * .28), (x + w - 6, y + h * .55),
                   (cx, y + h - 4), (x + 6, y + h * .55), (x + 6, y + h * .28)],
                  fill=TEAL, outline=INK)
        d.line([cx - 10, cy, cx - 2, cy + 9, cx + 12, cy - 10], fill=(255, 255, 255), width=4)
    elif kind == "court":
        d.rectangle([x + w * .12, y + h * .30, x + w * .88, y + h * .38], fill=INK)
        for i in range(4):
            xx = x + w * (.20 + i * .20)
            d.rectangle([xx, y + h * .38, xx + 7, y + h * .72], fill=INK)
        d.rectangle([x + w * .08, y + h * .72, x + w * .92, y + h * .80], fill=INK)
        d.polygon([(cx, y + 2), (x + w * .88, y + h * .30), (x + w * .12, y + h * .30)], fill=RED)
    elif kind == "plane":
        d.polygon([(x + 6, cy), (x + w * .55, cy - 12), (x + w - 4, cy - 22),
                   (x + w * .72, cy - 2), (x + w - 4, cy + 8), (x + w * .55, cy + 8)],
                  fill=INK)
        d.polygon([(x + w * .45, cy - 4), (x + w * .62, cy - 26), (x + w * .72, cy - 4)], fill=TEAL)
    elif kind == "flag":
        d.line([x + 10, y + 4, x + 10, y + h - 4], fill=INK, width=4)
        d.polygon([(x + 10, y + 6), (x + w - 8, y + h * .28), (x + 10, y + h * .52)], fill=RED)
        d.polygon([(x + 10, y + 6), (x + w * .55, y + h * .20), (x + 10, y + h * .34)], fill=(255, 255, 255))
    elif kind == "heli":
        d.ellipse([cx - 26, cy - 16, cx + 26, cy + 16], fill=TEAL, outline=INK)
        d.line([x + 4, cy - 22, x + w - 4, cy - 22], fill=INK, width=4)
        d.line([cx + 24, cy, x + w - 2, cy - 6], fill=INK, width=3)
        d.rectangle([cx - 4, cy + 14, cx + 4, cy + 24], fill=INK)
    elif kind == "crowd":
        for i, xx in enumerate([.22, .42, .62, .82]):
            px = x + w * xx
            d.ellipse([px - 8, y + h * .18, px + 8, y + h * .38], fill=INK if i % 2 == 0 else RED)
            d.pieslice([px - 12, y + h * .42, px + 12, y + h * .85], 180, 360, fill=INK if i % 2 == 0 else RED)
    elif kind == "drone":
        d.rectangle([cx - 12, cy - 8, cx + 12, cy + 8], fill=INK)
        for sx in (-1, 1):
            for sy in (-1, 1):
                px, py = cx + sx * 24, cy + sy * 14
                d.ellipse([px - 9, py - 3, px + 9, py + 3], outline=INK, width=2)
                d.line([cx + sx * 10, cy + sy * 6, px, py], fill=INK, width=2)
    elif kind == "money":
        d.rectangle([x + 6, y + h * .28, x + w - 6, y + h * .72], fill=GREEN, outline=INK)
        d.ellipse([cx - 13, cy - 13, cx + 13, cy + 13], outline=(255, 255, 255), width=3)
        d.text((cx, cy), "$", font=F_SANS_B(20), fill=(255, 255, 255), anchor="mm")
    elif kind == "lock":
        d.rectangle([cx - 16, cy - 4, cx + 16, cy + 20], fill=INK)
        d.arc([cx - 11, cy - 20, cx + 11, cy + 2], 180, 360, fill=INK, width=4)
        d.ellipse([cx - 3, cy + 4, cx + 3, cy + 10], fill=(255, 255, 255))
    elif kind == "globe":
        d.ellipse([cx - 24, cy - 24, cx + 24, cy + 24], outline=INK, width=3)
        d.ellipse([cx - 11, cy - 24, cx + 11, cy + 24], outline=INK, width=2)
        d.line([x + 4, cy, x + w - 4, cy], fill=INK, width=2)
        d.arc([cx - 24, cy - 12, cx + 24, cy + 12], 200, 340, fill=TEAL, width=3)
    else:
        d.ellipse([cx - 20, cy - 20, cx + 20, cy + 20], outline=INK, width=3)
        d.line([cx - 20, cy, cx + 20, cy], fill=INK, width=2)
        d.line([cx, cy - 20, cx, cy + 20], fill=INK, width=2)

# ---------------------------------------------------------------- world map
LAND = [
 ".................###..........................................",
 "....##########...###..........##########...##################...",
 "...############...........###############################......",
 "...#############.........#################################....",
 "....############.........####..###########################......",
 ".....##########..........###...#########################........",
 "......#########..........##....#######################.........",
 ".......#######...........##.....####################...........",
 "........#####..........########...##########....................",
 ".........###...........##########...######......................",
 "..........##............#########....####.......................",
 "...........####.........##########.....##........................",
 "............####........#########...............................",
 "............#####.......########................................",
 ".............####........#######..........##....................",
 ".............####........#######..........##....................",
 "..............###.........######................................",
 "..............###.........#####..................................",
 "...............##..........###.................#######...........",
 "...............#...........##................#########..........",
 "............................................########...........",
 ".............................................######....##.......",
 "..............................................####.....##.......",
]
# (lon, lat) -> map x,y inside box
def lonlat_to_xy(lon, lat, x, y, w, h):
    fx = (lon + 180.0) / 360.0
    fy = (82.0 - lat) / 142.0
    return x + int(fx * w), y + int(fy * h)

def draw_map(d, x, y, w, h, pins):
    d.rectangle([x, y, x + w, y + h], fill=(232, 240, 244), outline=INK, width=2)
    cols, rows = len(LAND[0]), len(LAND)
    cw, ch = w / cols, h / rows
    for r, row in enumerate(LAND):
        for c, ch_ in enumerate(row):
            if ch_ == "#":
                px, py = x + c * cw + cw / 2, y + r * ch + ch / 2
                d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=(120, 140, 150))
    for (lon, lat, num) in pins:
        px, py = lonlat_to_xy(lon, lat, x, y, w, h)
        d.ellipse([px - 9, py - 9, px + 9, py + 9], fill=RED, outline=(255, 255, 255), width=2)
        d.text((px, py), str(num), font=F_SANS_B(10), fill=(255, 255, 255), anchor="mm")

# ---------------------------------------------------------------- cards
TAG_FILL = {"OFFICIAL": GREEN, "REPORTED": TEAL, "CLAIM": GOLD}

def tag_chip(d, x, y, tag):
    f = F_SANS_B(9)
    tw = d.textlength(tag, font=f) + 10
    d.rounded_rectangle([x, y, x + tw, y + 15], radius=3, fill=TAG_FILL.get(tag, TEAL))
    d.text((x + tw / 2, y + 7.5), tag, font=f, fill=(255, 255, 255), anchor="mm")
    return tw

def num_badge(d, x, y, n, r=13):
    d.ellipse([x - r, y - r, x + r, y + r], fill=RED, outline=(255, 255, 255), width=2)
    d.text((x, y), str(n), font=F_SANS_B(13), fill=(255, 255, 255), anchor="mm")

def lead_card(d, x, y, w, h, s):
    d.rectangle([x, y, x + w, y + h], fill=CARD, outline=INK, width=2)
    d.rectangle([x + 1, y + 1, x + w - 1, y + 88], fill=(232, 240, 244))
    art(d, s["art"], x + w // 2 - 75, y + 8, 150, 76)
    num_badge(d, x + 18, y + 22, s["n"])
    tag_chip(d, x + w - 78, y + 10, s["tag"])
    yy = y + 94
    text(d, x + 10, yy, f"{s['place']} · {s['cat']}", F_SANS_B(10), RED)
    yy += 15
    for ln in wrap(d, s["title"], F_SERIF_B(17), w - 20)[:2]:
        text(d, x + 10, yy, ln, F_SERIF_B(17))
        yy += 20
    yy += 2
    for ln in wrap(d, s["body"], F_SANS(11), w - 20)[:2]:
        text(d, x + 10, yy, ln, F_SANS(11))
        yy += 14
    text(d, x + 10, y + h - 16, s["src"], F_SANS(9), GREY)

def small_card(d, x, y, w, h, s):
    d.rectangle([x, y, x + w, y + h], fill=CARD, outline=INK, width=1)
    art(d, s["art"], x + 6, y + 6, 52, 40)
    num_badge(d, x + 16, y + 16, s["n"], r=10)
    tag_chip(d, x + w - 62, y + 6, s["tag"])
    yy = y + 50
    text(d, x + 6, yy, f"{s['place']} · {s['cat']}", F_SANS_B(8), RED)
    yy += 12
    tlines = wrap(d, s["title"], F_SERIF_B(11), w - 12)[:2]
    for ln in tlines:
        text(d, x + 6, yy, ln, F_SERIF_B(11))
        yy += 13
    max_body = 2 if len(tlines) == 1 else 1
    for ln in wrap(d, s["body"], F_SANS(9), w - 12)[:max_body]:
        text(d, x + 6, yy, ln, F_SANS(9), GREY)
        yy += 11
    text(d, x + 6, y + h - 12, s["src"], F_SANS(8), GREY)

# ---------------------------------------------------------------- compose
def one_line(d, s, font, maxw, limit=64):
    if d.textlength(s, font=font) <= maxw:
        return s
    words, out = s.split(), ""
    for w in words:
        t = (out + " " + w).strip()
        if d.textlength(t + " …", font=font) <= maxw and len(t) <= limit:
            out = t
        else:
            break
    return out + " …" if out else s[:limit] + " …"

def compose():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    total = len(STORIES) + len(ALSO)
    # top bar
    d.rectangle([0, 0, W, 36], fill=INK)
    text(d, 24, 18, "THE WORLD IN ONE DAY", F_SANS_B(13), (255, 255, 255), anchor="lm")
    text(d, W - 24, 18, f"{total} STORIES · 10 REGIONS · EVERY ONE DATED FRIDAY 4 DECEMBER 2026",
         F_SANS_B(11), (255, 255, 255), anchor="rm")
    # masthead
    text(d, 24, 46, "Friday 4 December 2026", F_SERIF_B(58), INK)
    d.line([24, 112, W - 24, 112], fill=RED, width=3)
    # subhead: three biggest stories, shrunk to fit one line
    subs = [STORIES[0]["title"], STORIES[1]["title"], STORIES[2]["title"]]
    sub = " · ".join(subs)
    fsub = 15
    while fsub > 10 and d.textlength(sub, font=F_SERIF_I(fsub)) > W - 48:
        fsub -= 1
    if d.textlength(sub, font=F_SERIF_I(fsub)) > W - 48:
        sub = one_line(d, sub, F_SERIF_I(fsub), W - 48)
    text(d, 24, 120, sub, F_SERIF_I(fsub), RED)
    # stat strip
    x = 24
    cw = (W - 48) // 6
    for i, (num, lab) in enumerate(STATS):
        xx = x + i * cw
        if i:
            d.line([xx, 140, xx, 188], fill=GREY, width=1)
        text(d, xx + cw // 2, 142, num, F_SANS_B(24), RED, anchor="ma")
        for j, ln in enumerate(lab.split("\n")):
            text(d, xx + cw // 2, 168 + j * 11, ln, F_SANS(9), INK, anchor="ma")
    d.line([24, 192, W - 24, 192], fill=INK, width=1)
    # timeline
    d.rectangle([24, 198, W - 24, 220], fill=INK)
    text(d, 32, 209, "FRIDAY IN UTC", F_SANS_B(10), (255, 255, 255), anchor="lm")
    tx = 150
    for t, lab in TIMELINE:
        text(d, tx, 209, t, F_SANS_B(9), (255, 209, 102), anchor="lm")
        tx += d.textlength(t, font=F_SANS_B(9)) + 6
        text(d, tx, 209, lab, F_SANS(9), (255, 255, 255), anchor="lm")
        tx += d.textlength(lab, font=F_SANS(9)) + 16
    # region chips
    counts = {}
    for s in STORIES:
        counts[s["region"]] = counts.get(s["region"], 0) + 1
    x = 24
    for name, _ in REGIONS:
        n = counts.get(name, 0)
        label = f"{name} {n}"
        f = F_SANS_B(10)
        tw = d.textlength(label, font=f) + 16
        fill = RED if n >= 3 else (TEAL if n >= 1 else GREY)
        d.rounded_rectangle([x, 226, x + tw, 246], radius=4, fill=fill)
        d.text((x + tw / 2, 236), label, font=f, fill=(255, 255, 255), anchor="mm")
        x += tw + 6
    # lead cards
    lw = (W - 48 - 22) // 3
    for i in range(3):
        lead_card(d, 24 + i * (lw + 11), 254, lw, 200, STORIES[i])
    # small grid: 2 rows x 5
    sw = (W - 48 - 32) // 5
    for r in range(2):
        for c in range(5):
            idx = 3 + r * 5 + c
            small_card(d, 24 + c * (sw + 8), 462 + r * 120, sw, 112, STORIES[idx])
    # bottom: map + also list
    d.rectangle([24, 700, 354, 722], fill=INK)
    text(d, 32, 711, "WHERE IT HAPPENED", F_SANS_B(11), (255, 255, 255), anchor="lm")
    text(d, 346, 711, "pins carry story numbers 1–13", F_SANS(9), (255, 255, 255), anchor="rm")
    pins = [(s["lon"], s["lat"], s["n"]) for s in STORIES[:13]]
    draw_map(d, 24, 728, 330, 180, pins)
    text(d, 24, 914, "Every pin is a story above; the map is drawn in code, not a photo.",
         F_SANS(9), GREY)
    text(d, 24, 928, "Coverage: North America 19 · East Asia 8 ·",
         F_SANS(9), GREY)
    text(d, 24, 942, "Middle East 8 · South Asia 7 · Europe 5 ·",
         F_SANS(9), GREY)
    text(d, 24, 956, "Oceania 4 · Global 3 · S. America 3 · SE Asia 2 · Africa 1.",
         F_SANS(9), GREY)
    # also list
    ax = 370
    d.rectangle([ax, 700, W - 24, 722], fill=INK)
    text(d, ax + 8, 711, f"ALSO ON FRIDAY — STORIES {len(STORIES) + 1}–{total}", F_SANS_B(11),
         (255, 255, 255), anchor="lm")
    text(d, W - 32, 711, "every line dated Friday 4 Dec 2026", F_SANS(9), (255, 255, 255), anchor="rm")
    colw = (W - 24 - ax - 16) // 2
    f_item = F_SANS(8)
    f_num = F_SANS_B(8)
    f_pl = F_SANS_B(8)
    rows = (len(ALSO) + 1) // 2
    for i, (place, line) in enumerate(ALSO):
        col = 0 if i < rows else 1
        row = i if col == 0 else i - rows
        xx = ax + col * (colw + 16)
        yy = 730 + row * 10
        n = len(STORIES) + 1 + i
        d.text((xx, yy), f"{n}", font=f_num, fill=RED)
        nx = xx + d.textlength(f"{n} ", font=f_num) + 2
        d.text((nx, yy), f"{place}: ", font=f_pl, fill=INK)
        px = nx + d.textlength(f"{place}: ", font=f_pl)
        d.text((px, yy), one_line(d, line, f_item, ax + col * (colw + 16) + colw - px),
               font=f_item, fill=INK)
    # footer
    d.rectangle([24, 978, W - 24, 1012], fill=(232, 226, 208), outline=INK, width=1)
    text(d, 32, 984, "HOW SURE", F_SANS_B(10), INK)
    lx = 110
    for tag, desc in [("OFFICIAL", "on the record"), ("REPORTED", "wires / outlets"),
                      ("CLAIM", "one side's account, unverified")]:
        wch = tag_chip(d, lx, 984, tag)
        lx += wch + 4
        text(d, lx, 984, desc, F_SANS(9), INK)
        lx += d.textlength(desc, font=F_SANS(9)) + 14
    text(d, 32, 999, "DATE CHECK — Left out: anything first reported on another day. Compiled after Friday ended in UTC.",
         F_SANS(9), INK)
    return img

if __name__ == "__main__":
    img = compose()
    out = os.path.join(HERE, "poster.png")
    img.save(out, optimize=True)
    print("saved", out, os.path.getsize(out), "bytes", img.size)
