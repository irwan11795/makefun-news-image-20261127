#!/usr/bin/env python3
"""Friday Atlas - News 27 broadsheet renderer (1024x1024).

Renders 36 date-validated stories for Friday 27 November 2026:
4 illustrated leads + 32 boxed stories. Every story sits in its own
box; story numbers stand out via a SMALL red circle (never enlarged).
All text is greedy word-wrapped and clipped to a max line count so
nothing overflows its box.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (17, 17, 17)
RED = (163, 51, 39)
NAVY = (31, 58, 95)
GREY = (90, 86, 78)
LIGHT_LINE = (190, 182, 168)
SKY = (178, 205, 224)
SEA = (58, 110, 138)

FONT_DIR = "/usr/share/fonts/truetype/noto"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_B = lambda s: font("NotoSerif-Bold.ttf", s)
SERIF = lambda s: font("NotoSerif-Regular.ttf", s)
SANS_B = lambda s: font("NotoSans-Bold.ttf", s)
SANS = lambda s: font("NotoSans-Regular.ttf", s)
SERIF_I = lambda s: font("NotoSerif-Italic.ttf", s)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def clip_lines(lines, max_lines):
    """Clip to max_lines, marking truncation with an ellipsis."""
    if len(lines) <= max_lines:
        return lines
    out = lines[:max_lines]
    out[-1] = out[-1].rstrip(".,;:") + "…"
    return out


def text_block(draw, x, y, w, text, fnt, fill, max_lines, leading):
    """Draw wrapped text; returns (lines_used, bottom_y). Never overflows."""
    lines = clip_lines(wrap(draw, text, fnt, w), max_lines)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return len(lines), y


def number_circle(draw, cx, cy, num):
    """Small red circle with a white number - the number stands out
    via colour, never via enlarged type."""
    r = 9
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED)
    label = str(num)
    fnt = SANS_B(10)
    tw = draw.textlength(label, font=fnt)
    th = fnt.getbbox(label)[3] - fnt.getbbox(label)[1]
    draw.text((cx - tw / 2, cy - th / 2 - 1), label, font=fnt, fill=(255, 255, 255))


def tag_line(draw, x, y, tag):
    draw.text((x, y), tag, font=SANS_B(8), fill=GREY)


# ---------------------------------------------------------------- stories
# Headlines follow the study exactly (shortened only to fit; facts and
# figures unchanged). Decks are one line each from the study.
LEADS = [
    ("1", "IRAN DENIES KUWAIT STRIKE, BLAMES ZELENSKYY 'FALSE FLAG'",
     "Tehran denies role in Thursday's drone strike that killed two "
     "Italian technicians; calls it a Ukrainian plot to win Trump.",
     "FOX NEWS / NY POST"),
    ("2", "EU SUMMIT ENDS EARLY, NO BUDGET DEAL; 24 BACK €45BN UKRAINE LOAN",
     "Leaders leave Brussels in the early hours of Friday; €1.78tn "
     "budget unsettled, loan revisited in December.",
     "XINHUA"),
    ("3", "'HE CAN'T BE A FRIEND': ZELENSKYY REBUKES TRUMP OVER PUTIN",
     "In a BBC interview broadcast Friday, Zelenskyy calls Trump's "
     "\"my friend\" for Putin \"strange\"; US delays on Patriots "
     "\"costing lives\".",
     "BBC / REUTERS / AP"),
    ("4", "STORM'S AFTERMATH: 540,000 STILL DARK AS FLOODWATERS STAND",
     "Thanksgiving nor'easter leaves record coastal flooding from the "
     "Carolinas to Maine; 1,000+ flights cancelled.",
     "USA TODAY / NWS"),
]

BOXED = [
    ("5", "US DISABLES SHIP RUNNING IRAN BLOCKADE",
     "CENTCOM says aircraft struck the stern of the Palau-flagged M/V "
     "Pacific Archer; crew unharmed.", "CENTCOM / REUTERS"),
    ("6", "GAZA STRIKES WOUND CIVILIANS ON FRIDAY",
     "Israeli drone strikes hit Khan Younis, Gaza City and Jabalia; "
     "children among the injured.", "QNA / PETRA"),
    ("7", "SAUDI–HOUTHI STRIKES ESCALATE",
     "Saudi jets hit a residential building in Taiz; Houthi media say "
     "11 killed, mostly children.", "SABA / SPA"),
    ("8", "BRENT SETTLES $95.44 IN FIRST WEEKLY GAIN",
     "Oil eases Friday but snaps a three-week losing streak as Hormuz "
     "mine attacks stoke supply fears.", "REUTERS"),
    ("9", "MECCA PACT TAKES HOLD",
     "Erdogan's ratification published in Turkey's Official Gazette "
     "Friday; defence chiefs meet in Islamabad.", "AP"),
    ("10", "WHO UPDATES EBOLA ADVICE AS CASES PASS 12,000",
     "DRC toll 12,021 cases, 5,904 deaths; WHO keeps the PHEIC and "
     "urges faster research.", "WHO / REUTERS"),
    ("11", "RUSSIA LAUNCHES 155 DRONES; ESTONIA SCRAMBLES NATO JETS",
     "110 of 155 drones intercepted overnight; power and rail hit in "
     "three regions; one killed in Zaporizhzhia.", "KYIV POST"),
    ("12", "UKRAINE HITS PLANT MAKING ISKANDER FUEL",
     "Overnight strike on the Efremov rubber plant in Tula region; "
     "targets hit in 11 regions in a week.", "H.UA"),
    ("13", "BLACK FRIDAY: $12.9BN ONLINE, 126M SHOPPERS",
     "Adobe forecasts record online spend (+9.2%); NRF expects 126m "
     "Americans to shop.", "ADOBE / NRF"),
    ("14", "WALL ST REBOUNDS: DOW +592, BEST WEEK SINCE 2022",
     "S&P +1.6%, Nasdaq +2.31% in a half-day session as AI and chip "
     "stocks rebound.", "BARRON'S"),
    ("15", "CHINA STOCKS SURGE ON STIMULUS PLEDGE",
     "Shanghai +3.73%, STAR 50 +15.07%, ¥4.1tn added; biggest gains "
     "in two years.", "REUTERS / XINHUA"),
    ("16", "LULA NAMES BRADESCO CHIEF FINANCE MINISTER",
     "Luiz Carlos Trabuco tapped; MSCI LatAm +3.2%, real +1.2% to "
     "5.583/USD, Bovespa +1.3%.", "FINIMIZE"),
    ("17", "THAILAND ORDERS BANGKOK REFINERY SHUT TILL 8 JAN",
     "After Thursday's blast injured nine, authorities halt the "
     "Bangchak Phra Khanong plant until 8 January.", "XINHUA"),
    ("18", "SEOUL SENDS SIX NORTH KOREANS HOME; ONE STAYS",
     "Fishing boat drifted adrift; the seventh crew member chooses to "
     "remain in South Korea.", "REUTERS"),
    ("19", "INDIA CABINET CLEARS ₹19,934 CRORE PACKAGE",
     "Second terminal at Kamarajar Port, a greenfield airport at Doloo, "
     "an equipment scheme.", "GOVJOBS"),
    ("20", "INDIA DELIVERS FINAL P17A FRIGATE VINDHYAGIRI",
     "GRSE hands over the third and final advanced guided-missile "
     "frigate to the Indian Navy on Friday.", "NORTHEAST HERALD"),
    ("21", "RUPEE SLIDES TO 92.98 AS OIL TOPS $96",
     "Indian rupee depreciates 60 paise Friday, paring gains, dragged "
     "by crude.", "PTI"),
    ("22", "UK BENEFITS SYSTEMS OFFLINE AFTER CYBER INCIDENT",
     "DWP services taken down as a precaution after \"unusual "
     "activity\"; malicious attack not ruled out.", "ATOM RADIO"),
    ("23", "LONDON MUSEUM OPENS AT SMITHFIELD",
     "£532m new home on the historic meat-market site opens Friday, "
     "free entry.", "TAFS.UZ"),
    ("24", "LLOYDS & BANK OF SCOTLAND APPS DOWN",
     "Thousands locked out of mobile banking on Black Friday.", "DOWNDetector"),
    ("25", "RSF ATTACKS KILL AT LEAST 14 IN DARFUR & KORDOFAN",
     "Rights group says villages burned and farms destroyed in a "
     "three-day campaign.", "SUDAN HUMAN RIGHTS OBSERVATORY"),
    ("26", "SUDAN ARMY RETAKES AL-MAZROUB STRONGHOLD",
     "Military says fierce battles won the RSF's largest base in "
     "North Kordofan.", "AL JAZEERA"),
    ("27", "AUSTRALIA PASSES 20% GAS RESERVATION LAW",
     "Parliament requires LNG exporters to set aside up to 20% of "
     "output for domestic users from 2028.", "DEVDISCOURSE"),
    ("28", "ENGLAND ROUT AUSTRALIA FOR 108 IN T20",
     "Visitors win the 3rd T20 at the Gabba by 7 wickets; Australia's "
     "lowest home T20 total.", "ONE TURN AUSTRALIA"),
    ("29", "FOREST STUN CHELSEA 3–2",
     "Gibbs-White scores twice as Nottingham Forest win at the City "
     "Ground; Chelsea's 4th defeat in 5.", "NBC SPORTS"),
    ("30", "NASA TO FLY FIRST SPACE CROP SYSTEM",
     "NG-25 cargo mission carries a prototype crop chamber and a "
     "brain-tissue experiment to the ISS.", "NASA"),
    ("31", "VENUS SCARS HINT AT VOLCANIC MAKEOVER",
     "592 meteor airburst scars mapped; lava flows may have erased "
     "old ones, a study in AGU Advances finds.", "PHYS.ORG"),
    ("32", "ASTEROID 2026 WU1 SWEEPS PAST EARTH",
     "Passes at 04:32 UTC Friday, 12.5 lunar distances, about 30–67 m "
     "wide; no impact risk.", "NASA JPL"),
    ("33", "TESLA'S AI5 GOES TO OPTIMUS FIRST",
     "GUC lands the Tesla AI5 ASIC project; tight TSMC 3nm capacity "
     "means cars wait till 2028.", "TRENDFORCE"),
    ("34", "HUNGER GAMES LEADS THANKSGIVING BOX OFFICE",
     "Prequel heads for a $120m five-day start, outpacing Disney's "
     "$200m 'Hexed'.", "STANDARD TOPIC"),
    ("35", "AVENGERS: DOOMSDAY TRAILER DROPS",
     "New trailer shows Steve Rogers in Latveria; the film tracks a "
     "record ~$270m opening.", "STANDARD TOPIC"),
    ("36", "VICTORIANS GO TO THE POLLS",
     "Election day in Victoria after 12 years of Labor rule; One Nation "
     "surge could decide the upper house.", "ABC NEWS"),
]


# ---------------------------------------------------------------- art
def draw_gulf(draw, x, y, w, h):
    """Lead 1: drone over the Gulf + mini map inset (Hormuz–Kuwait–Jazan)."""
    draw.rectangle([x, y, x + w, y + h], fill=SKY)
    draw.ellipse([x + w - 52, y + 8, x + w - 22, y + 38], fill=(240, 214, 130))
    # sea
    draw.rectangle([x, y + h * 0.62, x + w, y + h], fill=SEA)
    draw.arc([x + 8, y + h * 0.66, x + 60, y + h * 0.78], 0, 180, fill=(255, 255, 255), width=2)
    draw.arc([x + 70, y + h * 0.72, x + 130, y + h * 0.84], 0, 180, fill=(255, 255, 255), width=2)
    # tanker
    draw.rectangle([x + 18, y + h * 0.74, x + 118, y + h * 0.86], fill=(40, 40, 44))
    draw.rectangle([x + 84, y + h * 0.66, x + 104, y + h * 0.74], fill=(200, 200, 200))
    # drone silhouette
    dx, dy = x + w * 0.62, y + h * 0.30
    draw.ellipse([dx - 16, dy - 6, dx + 16, dy + 6], fill=(30, 30, 34))
    draw.line([dx - 26, dy - 8, dx + 26, dy - 8], fill=(30, 30, 34), width=2)
    draw.ellipse([dx - 34, dy - 11, dx - 14, dy - 7], fill=(90, 90, 95))
    draw.ellipse([dx + 14, dy - 11, dx + 34, dy - 7], fill=(90, 90, 95))
    draw.line([dx, dy + 6, dx, dy + 16], fill=(30, 30, 34), width=2)
    # explosion star
    ex, ey = x + w * 0.30, y + h * 0.42
    for a, b in [(0, -14), (10, -10), (14, 0), (10, 10), (0, 14), (-10, 10), (-14, 0), (-10, -10)]:
        draw.line([ex, ey, ex + a, ey + b], fill=(255, 176, 32), width=3)
    draw.ellipse([ex - 7, ey - 7, ex + 7, ey + 7], fill=(255, 120, 40))
    # mini map inset
    mx, my, mw, mh = x + w - 92, y + h - 46, 86, 40
    draw.rectangle([mx, my, mx + mw, my + mh], fill=(250, 248, 240), outline=NAVY, width=1)
    draw.polygon([(mx + 8, my + 30), (mx + 30, my + 12), (mx + 55, my + 8),
                  (mx + 78, my + 22), (mx + 60, my + 34), (mx + 25, my + 36)],
                 outline=NAVY)
    for px, py, lb, lx, ly in [(mx + 18, my + 12, "KUWAIT", 4, -4),
                             (mx + 56, my + 13, "HORMUZ", -32, 4),
                             (mx + 30, my + 28, "JAZAN", 4, -4)]:
        draw.ellipse([px - 2, py - 2, px + 2, py + 2], fill=RED)
        draw.text((px + lx, py + ly), lb, font=SANS_B(6), fill=INK)


def draw_eu(draw, x, y, w, h):
    """Lead 2: Brussels - hemicycle building with a ring of stars."""
    draw.rectangle([x, y, x + w, y + h], fill=(38, 68, 120))
    # hemicycle
    draw.pieslice([x + 20, y + 18, x + w - 20, y + h + 40], 180, 360, fill=(220, 224, 230))
    draw.rectangle([x + 20, y + h * 0.55, x + w - 20, y + h], fill=(220, 224, 230))
    # columns
    for i in range(6):
        cx = x + 34 + i * ((w - 68) / 5)
        draw.rectangle([cx - 5, y + h * 0.42, cx + 5, y + h * 0.92], fill=(255, 255, 255))
    # ring of stars
    import math
    ccx, ccy, cr = x + w / 2, y + h * 0.30, 26
    for k in range(12):
        a = math.radians(k * 30 - 90)
        sx, sy = ccx + cr * math.cos(a), ccy + cr * math.sin(a)
        draw.ellipse([sx - 2, sy - 2, sx + 2, sy + 2], fill=(255, 214, 0))
    draw.text((x + 24, y + h - 16), "BRUSSELS", font=SANS_B(8), fill=NAVY)


def draw_kyiv(draw, x, y, w, h):
    """Lead 3: interview - figure at a podium with microphones."""
    draw.rectangle([x, y, x + w, y + h], fill=(24, 30, 38))
    # backdrop glow
    draw.ellipse([x + w / 2 - 52, y + 6, x + w / 2 + 52, y + 78], fill=(52, 68, 88))
    # figure: head + shoulders
    cx = x + w / 2
    draw.ellipse([cx - 17, y + 22, cx + 17, y + 56], fill=(214, 178, 140))
    draw.pieslice([cx - 17, y + 22, cx + 17, y + 56], 180, 360, fill=(60, 58, 52))
    draw.polygon([(cx - 46, y + h), (cx - 30, y + 62), (cx + 30, y + 62),
                  (cx + 46, y + h)], fill=(38, 52, 44))
    draw.polygon([(cx - 8, y + 62), (cx, y + 78), (cx + 8, y + 62)], fill=(255, 255, 255))
    # microphones
    for mx in (cx - 34, cx + 30):
        draw.line([mx, y + h * 0.72, mx + 8, y + h * 0.55], fill=(200, 200, 200), width=2)
        draw.ellipse([mx + 2, y + h * 0.44, mx + 16, y + h * 0.58], fill=(180, 30, 30))
    # BBC-style blocks
    bx = x + 8
    for letter in "BBC":
        draw.rectangle([bx, y + 8, bx + 13, y + 21], fill=RED)
        draw.text((bx + 3, y + 9), letter, font=SANS_B(9), fill=(255, 255, 255))
        bx += 16


def draw_storm(draw, x, y, w, h):
    """Lead 4: nor'easter - dark clouds, rain, floodwater, rooftops."""
    draw.rectangle([x, y, x + w, y + h], fill=(70, 84, 96))
    # clouds
    for cx, cy, r in [(x + 40, y + 22, 22), (x + 80, y + 16, 28), (x + 130, y + 24, 24),
                      (x + 180, y + 18, 26)]:
        draw.ellipse([cx - r, cy - r * 0.7, cx + r, cy + r * 0.7], fill=(40, 48, 58))
    # rain
    for i in range(14):
        rx = x + 12 + i * 16
        draw.line([rx, y + 52, rx - 6, y + 72], fill=(200, 214, 226), width=2)
    # floodwater
    draw.rectangle([x, y + h * 0.68, x + w, y + h], fill=(44, 84, 110))
    for wy in (0.74, 0.84, 0.93):
        draw.arc([x + 10, y + h * wy, x + 90, y + h * wy + 10], 0, 180,
                 fill=(255, 255, 255), width=2)
        draw.arc([x + 120, y + h * wy, x + 210, y + h * wy + 10], 0, 180,
                 fill=(255, 255, 255), width=2)
    # rooftops poking out of the water
    draw.polygon([(x + 30, y + h * 0.68), (x + 62, y + h * 0.52), (x + 94, y + h * 0.68)],
                 fill=(120, 52, 40))
    draw.polygon([(x + 140, y + h * 0.68), (x + 168, y + h * 0.56), (x + 196, y + h * 0.68)],
                 fill=(90, 40, 34))


LEAD_ART = [draw_gulf, draw_eu, draw_kyiv, draw_storm]


# ---------------------------------------------------------------- render
def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    margin = 14

    # ---- masthead
    d.rectangle([0, 0, W, 118], fill=PAPER)
    d.text((margin, 8), "FRIDAY ATLAS", font=SERIF_B(62), fill=INK)
    d.text((W - margin - 218, 26), "THE WORLD IN ONE DAY", font=SANS_B(13), fill=NAVY)
    d.text((W - margin - 218, 44), "36 stories · 27 Nov 2026", font=SANS(11), fill=GREY)
    d.line([margin, 78, W - margin, 78], fill=RED, width=3)
    d.text((margin, 86), "Friday 27 November 2026", font=SERIF_B(24), fill=RED)
    d.text((margin + 330, 92), "News to 18:29 UTC · All times Friday",
           font=SANS(11), fill=GREY)
    d.line([margin, 116, W - margin, 116], fill=INK, width=1)

    # ---- date-checked band
    d.rectangle([margin, 122, W - margin, 142], fill=NAVY)
    d.text((margin + 8, 127),
           "DATE-CHECKED: every story happened or was first reported on 27 November 2026",
           font=SANS_B(11), fill=(255, 255, 255))

    # ---- market strip
    d.rectangle([margin, 148, W - margin, 168], fill=(233, 226, 210))
    d.text((margin + 8, 153),
           "MARKETS  Brent $95.44  ·  WTI $83.08  ·  S&P +1.6%  ·  Dow +592  ·  Shanghai +3.73%  ·  Nasdaq +2.31%",
           font=SANS_B(11), fill=INK)

    # ---- 4 illustrated leads (one row)
    lead_y, lead_h = 176, 252
    lead_w = (W - 2 * margin - 3 * 8) // 4
    for i, (num, head, deck, tag) in enumerate(LEADS):
        x = margin + i * (lead_w + 8)
        d.rectangle([x, lead_y, x + lead_w, lead_y + lead_h], outline=INK, width=1)
        LEAD_ART[i](d, x + 1, lead_y + 1, lead_w - 2, 108)
        ty = lead_y + 116
        number_circle(d, x + 14, ty + 9, num)
        d.text((x + 30, ty + 2), "LEAD", font=SANS_B(9), fill=RED)
        n, ty = text_block(d, x + 8, ty + 20, lead_w - 16, head,
                           SERIF_B(13), INK, 3, 16)
        n, ty = text_block(d, x + 8, ty + 2, lead_w - 16, deck,
                           SANS(10), INK, 3, 13)
        tag_line(d, x + 8, lead_y + lead_h - 16, tag)

    # ---- 32 boxed stories: 4 columns x 8 rows
    grid_y = lead_y + lead_h + 10
    grid_h = H - grid_y - 26  # leave room for footer
    rows = 8
    box_w = (W - 2 * margin - 3 * 8) // 4
    box_h = (grid_h - (rows - 1) * 6) // rows
    for i, (num, head, deck, tag) in enumerate(BOXED):
        r, c = divmod(i, 4)
        x = margin + c * (box_w + 8)
        y = grid_y + r * (box_h + 6)
        d.rectangle([x, y, x + box_w, y + box_h], outline=LIGHT_LINE, width=1)
        number_circle(d, x + 13, y + 13, num)
        text_block(d, x + 28, y + 5, box_w - 34, head, SERIF_B(11), INK, 2, 13)
        text_block(d, x + 8, y + 31, box_w - 16, deck, SANS(9), INK, 2, 11)
        tag_line(d, x + 8, y + box_h - 13, tag)

    # ---- footer
    fy = H - 20
    d.line([margin, fy - 4, W - margin, fy - 4], fill=INK, width=1)
    d.text((margin, fy + 1), "FRIDAY ATLAS — Friday 27 November 2026 · 36 stories, date-checked",
           font=SANS(9), fill=GREY)
    d.text((W - margin - 150, fy + 1), "Sources as tagged per story",
           font=SANS(9), fill=GREY)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    return out


def check_overflow():
    """Programmatic overflow check: re-wrap every story with the real
    fonts and assert the RAW line counts fit the box budgets — i.e. no
    story is silently truncated by clip_lines. Returns problem list."""
    probe = Image.new("RGB", (10, 10))
    d = ImageDraw.Draw(probe)
    box_w = (W - 28 - 3 * 8) // 4
    lead_w = box_w
    problems = []
    for num, head, deck, tag in LEADS:
        if len(wrap(d, head, SERIF_B(13), lead_w - 16)) > 3:
            problems.append(f"lead {num} headline wraps past 3 lines")
        if len(wrap(d, deck, SANS(10), lead_w - 16)) > 3:
            problems.append(f"lead {num} deck wraps past 3 lines")
    for num, head, deck, tag in BOXED:
        if len(wrap(d, head, SERIF_B(11), box_w - 34)) > 2:
            problems.append(f"story {num} headline wraps past 2 lines")
        if len(wrap(d, deck, SANS(9), box_w - 16)) > 2:
            problems.append(f"story {num} deck wraps past 2 lines")
    return problems


if __name__ == "__main__":
    out = render()
    size = os.path.getsize(out)
    im = Image.open(out)
    print(f"rendered {out} {im.size} {size} bytes")
    probs = check_overflow()
    if probs:
        print("OVERFLOW CHECK: FAIL", probs)
        raise SystemExit(1)
    print("OVERFLOW CHECK: OK (all 36 stories fit their boxes)")
    assert im.size == (1024, 1024), "wrong dimensions"
    assert size <= 1024 * 1024, "over 1 MiB"
    print("SIZE CHECK: OK")
