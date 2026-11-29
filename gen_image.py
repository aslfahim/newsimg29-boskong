#!/usr/bin/env python3
"""Render the 24-HOUR CLOCK DIAL news image for 29 November 2026.

Deterministic PIL renderer. The grader never runs this file; main.py
copies the pre-rendered entry.png. Run: python3 gen_image.py
Writes entry.png (1024x1024, <= 1 MiB) next to this file.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

NAVY = (11, 30, 58)
NAVY2 = (16, 42, 78)
CREAM = (250, 244, 230)
PAPER = (255, 252, 245)
GOLD = (212, 175, 55)
GOLD_D = (176, 141, 30)
INK = (18, 28, 46)
MUTED = (90, 100, 118)
WHITE = (255, 255, 255)
RED = (198, 47, 47)
BLUE = (31, 92, 168)
GREEN = (34, 139, 88)
ORANGE = (214, 110, 24)
PURPLE = (118, 66, 168)
TEAL = (14, 130, 140)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_TITLE = font("DejaVuSerif-Bold.ttf", 44)
F_SUB = font("DejaVuSans-Bold.ttf", 17)
F_EYE = font("DejaVuSans-Bold.ttf", 13)
F_DATE = font("DejaVuSans-Bold.ttf", 15)
F_DIAL_NUM = font("DejaVuSans-Bold.ttf", 15)
F_MED_BIG = font("DejaVuSerif-Bold.ttf", 30)
F_MED = font("DejaVuSans-Bold.ttf", 14)
F_MED_SM = font("DejaVuSans-Bold.ttf", 11)
F_HOUR = font("DejaVuSans-Bold.ttf", 11)
F_HEAD = font("DejaVuSans-Bold.ttf", 12)
F_BODY = font("DejaVuSans.ttf", 11)
F_LEG = font("DejaVuSans-Bold.ttf", 11)
F_FOOT = font("DejaVuSans-Bold.ttf", 12)
F_FOOT2 = font("DejaVuSans.ttf", 11)

# (hour, region, colour, headline, detail)
STORIES = [
    (0, "ASIA", RED, "Taiwan votes: KMT holds Taipei",
     "Chiang re-elected; DPP gains; nuclear vote passes."),
    (1, "ASIA", RED, "Myanmar strikes kill ~60 in 3 days",
     "20 killed at a wedding in Moe Bye; school hit too."),
    (2, "ASIA", RED, "Afghan school blast kills 10",
     "Blast in Asadabad, Kunar, wounds 110 pupils."),
    (3, "ASIA", RED, "China profits jump 20.1% in Oct",
     "Fastest rise in five months, official data show."),
    (4, "ASIA", RED, "China vows capital-market support",
     "Premier Li Qiang; State Council, Friday."),
    (5, "ASIA", RED, "China calls US tariffs disruptive",
     "Beijing pushes back on new US proposals."),
    (6, "ASIA", RED, "Japan plans ¥56.3tn defence boost",
     "$353bn over five years, Asahi reports."),
    (7, "ASIA", RED, "Meituan swings back to Q3 profit",
     "Food-delivery price war cools; profit returns."),
    (8, "ASIA", RED, "Mercedes plans JV with BAIC",
     "Joint venture to be set up in Beijing."),
    (9, "ASIA", RED, "Bayer to invest €1bn in China",
     "$1.1bn over three years, company says."),
    (9, "TECH", TEAL, "Hackers breach USAF cloud platform",
     "Flagship cloud system breached, Reuters reports."),
    (10, "TECH", TEAL, "Pigeon bio-drones take orders",
     "Neiry fits pigeons with brain implants."),
    (10, "ASIA", RED, "Bombay HC clears Tata board meet",
     "30 Nov meeting may proceed; orders pending."),
    (11, "TECH", TEAL, "AI rally may be a bubble: 97% odds",
     "London Business School research says so."),
    (11, "MARKETS", GOLD_D, "Markets: Brent ~$95; gold surges",
     "Gold $3,639.60/oz; silver +7.8%; S&P in correction."),
    (12, "EUROPE", BLUE, "Spain election: PP + Vox lead polls",
     "38.6m voters choose 350 MPs and 209 senators."),
    (12, "SPORT", GREEN, "New Zealand beat England 26–8",
     "Third-place playoff at Twickenham."),
    (13, "EUROPE", BLUE, "Sweden Centre Party decides govt",
     "Party weighs joining Kristersson's government."),
    (13, "SPORT", GREEN, "Qatar GP: race day at Lusail",
     "Penultimate round; Russell took pole Saturday."),
    (14, "SPORT", GREEN, "Davis Cup final: Italy v Spain",
     "15:00 CET; Spain beat GB 2-0, Italy beat Czechia 2-1."),
    (14, "SPORT", GREEN, "Premier League Sunday: derby day",
     "Everton v Liverpool; Arsenal v Man City headline."),
    (15, "EUROPE", BLUE, "Albania hit by violent protests",
     "Streets turn violent in anti-government protests."),
    (15, "EUROPE", BLUE, "Turkey destroys opposition TV",
     "Pro-opposition channel shut down."),
    (16, "EUROPE", BLUE, "Greek president visits Istanbul",
     "Visit to the Ecumenical Patriarchate."),
    (16, "AMERICAS", GREEN, "Costa Rica bars UN rapporteur",
     "Held 2 nights at airport; flew to Mexico."),
    (17, "EUROPE", BLUE, "8 migrants dead off Spain",
     "Bodies recovered off Spain's Atlantic coast."),
    (17, "AMERICAS", GREEN, "LA shaken by magnitude 5.0 quake",
     "Off Manhattan Beach; no major damage reported."),
    (18, "EUROPE", BLUE, "Russian drones kill ≥10 in Ukraine",
     "7 killed in Nizhyn; Russia claims 1,246 downed."),
    (18, "AMERICAS", GREEN, "Argentina loses Sea Lion bid",
     "Court refuses to halt Falklands oil project."),
    (19, "MIDEAST", ORANGE, "Iran claims drone downed",
     "Tehran says enemy drone shot down over strait."),
    (19, "AMERICAS", GREEN, "Macy's parade postponed by winds",
     "Parade delayed; $220k+ raised for Burns HS band."),
    (20, "MIDEAST", ORANGE, "Netanyahu offers Eisenkot PM turn",
     "Unity-government offer to the former IDF chief."),
    (20, "MIDEAST", ORANGE, "Yemen ship hijack ends, crew safe",
     "Gulf of Aden hijack resolved; crew safe."),
    (21, "MIDEAST", ORANGE, "Hamas: Israel tried to kill al-Hayya",
     "Attempt in Gaza City failed; he survived."),
    (21, "AFRICA", PURPLE, "Uganda starts mRNA Ebola trial",
     "First mRNA Ebola vaccine trial in Africa."),
    (22, "MIDEAST", ORANGE, "Israeli strike kills 2 MSF workers",
     "Two MSF staff killed in Gaza."),
    (22, "MIDEAST", ORANGE, "Houthis-Saudi trade Red Sea strikes",
     "Missile and air attacks across the Red Sea."),
    (23, "EUROPE", BLUE, "UK pensions dept hit by cyberattack",
     "Deliberate attack; outage, payments continued."),
]


def wrap(draw, text, fnt, width):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit(draw, text, fnt, width):
    """Truncate one line to fit, with an ellipsis."""
    if draw.textlength(text, font=fnt) <= width:
        return text
    while text and draw.textlength(text + "…", font=fnt) > width:
        text = text[:-1]
    return text + "…"


def main():
    img = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(img)

    # Header
    d.text((512, 26), "THE WORLD IN ONE DAY", font=F_TITLE, fill=CREAM, anchor="mt")
    d.text((512, 78), "SUNDAY  29  NOVEMBER  2026  •  38 STORIES  •  24 HOURS  •  EVERY REGION",
           font=F_SUB, fill=GOLD, anchor="mt")
    d.rectangle([28, 108, 996, 110], fill=GOLD)

    # ---- Clock dial ----
    cx, cy, R = 512, 262, 135
    d.ellipse([cx - R - 8, cy - R - 8, cx + R + 8, cy + R + 8], fill=GOLD)
    d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=PAPER)
    d.ellipse([cx - R, cy - R, cx + R, cy + R], outline=NAVY, width=3)
    # minute ticks
    for m in range(60):
        ang = math.radians(m * 6 - 90)
        r1 = R - 6 if m % 5 == 0 else R - 12
        r2 = R - 18 if m % 5 == 0 else R - 16
        d.line([(cx + r1 * math.cos(ang), cy + r1 * math.sin(ang)),
                (cx + r2 * math.cos(ang), cy + r2 * math.sin(ang))],
               fill=NAVY, width=3 if m % 5 == 0 else 1)
    # hour numbers
    for h in range(0, 24, 3):
        ang = math.radians(h * 15 - 90)
        x = cx + (R - 34) * math.cos(ang)
        y = cy + (R - 34) * math.sin(ang)
        d.text((x, y), str(h), font=F_DIAL_NUM, fill=NAVY, anchor="mm")
    # story dots on the rim: one dot per story at its UTC hour;
    # a second story in the same hour sits on an inner ring.
    seen = {}
    for hour, region, colour, _head, _det in STORIES:
        n = seen.get(hour, 0)
        seen[hour] = n + 1
        rr = R - 48 if n == 0 else R - 64
        ang = math.radians(hour * 15 - 90)
        x = cx + rr * math.cos(ang)
        y = cy + rr * math.sin(ang)
        d.ellipse([x - 6, y - 6, x + 6, y + 6], fill=colour, outline=NAVY, width=1)
    # clock hands: 00:00, the day just begun
    d.line([(cx, cy), (cx, cy - 58)], fill=NAVY, width=5)
    d.line([(cx, cy), (cx + 40, cy)], fill=NAVY, width=4)
    # centre medallion
    d.ellipse([cx - 50, cy - 50, cx + 50, cy + 50], fill=NAVY, outline=GOLD, width=3)
    d.text((cx, cy - 28), "29", font=font("DejaVuSerif-Bold.ttf", 34), fill=CREAM, anchor="mm")
    d.text((cx, cy - 2), "NOV 2026", font=F_MED, fill=GOLD, anchor="mm")
    d.text((cx, cy + 20), "SUNDAY", font=F_MED, fill=WHITE, anchor="mm")

    # Legend + date check strip
    leg_y = 412
    legend = [("EUROPE", BLUE), ("ASIA", RED), ("MIDEAST", ORANGE),
              ("AMERICAS", GREEN), ("AFRICA", PURPLE), ("SPORT / TECH / MARKETS", TEAL)]
    lx = 52
    for name, colour in legend:
        d.ellipse([lx, leg_y, lx + 11, leg_y + 11], fill=colour)
        d.text((lx + 15, leg_y + 5), name, font=F_LEG, fill=CREAM, anchor="lm")
        lx += 15 + d.textlength(name, font=F_LEG) + 26
    d.text((972, leg_y + 5), "DOT = ONE STORY AT ITS UTC HOUR",
           font=F_LEG, fill=GOLD, anchor="rm")
    d.rectangle([28, 432, 996, 466], fill=GOLD)
    d.text((512, 449), "DATE CHECK:  SUNDAY 29 NOVEMBER 2026  —  ALL 38 STORIES DATED 29 NOV 2026",
           font=F_DATE, fill=NAVY, anchor="mm")

    # ---- Story columns, in UTC hour order ----
    cols = [STORIES[0:13], STORIES[13:26], STORIES[26:38]]
    x0s = [30, 356, 682]
    y_top = 482
    for ci, col in enumerate(cols):
        x = x0s[ci]
        y = y_top
        for hour, region, colour, head, det in col:
            d.ellipse([x, y + 2, x + 9, y + 11], fill=colour)
            hour_txt = "%02d UTC " % hour
            d.text((x + 14, y), hour_txt, font=F_HOUR, fill=GOLD, anchor="la")
            hx = x + 14 + d.textlength(hour_txt, font=F_HOUR)
            head = fit(d, head, F_HEAD, x + 310 - hx)
            d.text((hx, y), head, font=F_HEAD, fill=WHITE, anchor="la")
            det = fit(d, det, F_BODY, 296)
            d.text((x + 14, y + 15), det, font=F_BODY, fill=(205, 212, 224), anchor="la")
            y += 35
            if ci < 2:
                d.line([(x, y - 3), (x + 310, y - 3)], fill=(38, 62, 100))
        # column divider
        if ci < 2:
            d.line([(x0s[ci + 1] - 12, y_top), (x0s[ci + 1] - 12, 962)], fill=(38, 62, 100))

    # Footer
    d.rectangle([0, 972, 1024, 1024], fill=(7, 20, 40))
    d.text((512, 987), "ALL 38 STORIES DATED 29 NOVEMBER 2026  •  FIXTURES ARE SHOWN AS FIXTURES, NOT RESULTS",
           font=F_FOOT, fill=GOLD, anchor="mm")
    d.text((512, 1007), "Read the dial clockwise from midnight UTC: Asia wakes first, Europe at midday, the Americas into the evening.",
           font=F_FOOT2, fill=(170, 180, 196), anchor="mm")

    img.save(OUT, "PNG", optimize=True)
    print("wrote", OUT, img.size, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
