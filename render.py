#!/usr/bin/env python3
"""Render the front page of 'The World in One Day' for Sunday 6 December 2026.

Draws a 1024x1024 newspaper front page summarising the verified world news
of 6 December 2026 and writes it to entry.png next to this script (or to the
path in ENTRY_PNG). Deterministic: fixed strings, fixed layout, no network,
no randomness, no timestamps in the output.
"""
import os
import sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
HERE = os.path.dirname(os.path.abspath(__file__))

PAPER = (251, 247, 238)
INK = (22, 22, 22)
RED = (176, 30, 36)
NAVY = (31, 58, 95)
GREY = (96, 96, 96)
RULE = (70, 70, 70)
LIGHT = (232, 226, 212)
OCEAN = (222, 233, 240)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit_one_line(draw, text, fnt, max_w):
    """Truncate with an ellipsis so the text fits on one line."""
    if draw.textlength(text, font=fnt) <= max_w:
        return text
    while text and draw.textlength(text + "...", font=fnt) > max_w:
        text = text[:-1]
    return text + "..."


def rule(draw, x0, y, x1, width=1, color=RULE):
    draw.line([(x0, y), (x1, y)], fill=color, width=width)


# ---------------------------------------------------------------- stories
# Every item below was verified against news reports dated 6 December 2026
# (event happened that day, or was first reported / updated that day).
LEADS = [
    ("GAZA  |  LEAD STORY",
     "ISRAEL SAYS IT KILLED HAMAS MILITARY CHIEF IN GAZA DAWN STRIKE",
     "Nafiz Sobaih died with three other commanders in a Gaza City apartment "
     "strike; six people were killed in all, including two children, Gaza "
     "health officials said. Hamas confirmed the deaths."),
    ("STRAIT OF HORMUZ",
     "HORMUZ BURNS; U.S. PROBES F-16 FRIENDLY FIRE",
     "Iran said five tankers caught fire in the Strait of Hormuz on "
     "Saturday, a day after a U.S. F-16 went down nearby on Friday. "
     "U.S. officials said on Sunday they are probing possible friendly "
     "fire; the pilot was rescued by a drone boat."),
    ("WASHINGTON",
     "SCHUMER TO QUIT IN 2028: \u201cPASS THE TORCH\u201d",
     "Senate Democratic leader Chuck Schumer, 76, will not seek re-election, "
     "ending a career in Congress of nearly 50 years. He becomes majority "
     "leader when the new Congress meets in January."),
]

# (tag, headline, one-line summary) -- 27 items, 3 columns x 9 rows.
GRID = [
    ("ISRAEL", "Eisenkot faces midnight deadline",
     "Midnight deadline to claim a government, or ask for more time"),
    ("PAKISTAN", "Barrick halts mine after 8 hostages killed",
     "Gunmen stormed the mine; three foreigners among the eight dead."),
    ("CHINA", "Fujian tunnel fire toll confirmed at 26",
     "State Council to oversee the probe; three hurt are improving."),
    ("QATAR", "Doha Forum honours Guterres",
     "UN chief takes the forum award; Iran hints at a doctrine shift."),
    ("GAMBIA", "Barrow leads count, no winner yet",
     "President leads on 38.8% as 89.6% of results are reported."),
    ("UKRAINE", "Six killed in Zaporizhzhia strikes",
     "A drone hit a Christmas-tree gathering, wounding five, a toddler."),
    ("BRITAIN", "MI6: 600,000 Russian troops killed",
     "Spy chief: Russia has suffered 1.6 million casualties in all."),
    ("RED SEA", "Houthi missile hits Saudi port pier",
     "Coalition hits back; drones bound for Riyadh are intercepted."),
    ("PORTUGAL", "Azores floods injure at least five",
     "Floods on Sao Miguel sweep cars away and displace dozens."),
    ("SPORT", "Verstappen wins Abu Dhabi finale",
     "Late pass on Piastri wins the finale; Antonelli takes the title."),
    ("TECH", "Meta barred 1.54m teen accounts",
     "First-year tally under Australia's under-16 social media ban."),
    ("MARKETS", "Bitcoin slides to $44,341",
     "Down 25.6% in five days as crypto falls; ether drops 15.6%."),
    ("JAPAN", "Bank of Japan eyes third rate rise",
     "A third rise this year would be the first in 37 years, reports say."),
    ("TECH", "Nvidia chief grilled over China",
     "Congress questions Jensen Huang as chip export controls expand."),
    ("TECH", "AI finds cracks in cryptography",
     "Anthropic and OpenAI research raises fears; NSA urges a shift."),
    ("CHINA", "China tested space missile shield",
     "Reuters: a satellite tried to intercept a missile in October."),
    ("SPORT", "Dunne takes Formula 2 title",
     "Alex Dunne is the first Irish driver to win the F2 title in Abu Dhabi."),
    ("PHILIPPINES", "Manila: China fired water cannon",
     "Philippines says a Chinese ship fired on its vessel at sea."),
    ("UKRAINE", "Kyiv power plant hit in dawn strike",
     "Missiles hit a Kyiv power plant; heating cut in districts."),
    ("SAUDI ARABIA", "Drone hits Riyadh's Faisaliah Tower",
     "Drone struck the tower a day after Houthis named it a target."),
    ("NORTH KOREA", "Kim hails 'best year' with China",
     "State media: Beijing summit capped best year ever in China ties."),
    ("CONGO", "Ebola deaths pass 6,000",
     "Outbreak toll in Congo tops 6,000 dead."),
    ("CANADA", "Carney: 2030 climate goal missed",
     "Prime minister says Canada will miss its 2030 emissions target."),
    ("USA", "Shutdown deal race, deadline Dec 11",
     "Congress works on a funding deal five days before money runs out."),
    ("SENEGAL", "Faye visits Bargny boat families",
     "About 200 people died trying to reach Europe by sea this week."),
    ("CHINA", "Ex-security vice-minister probed",
     "Meng Qingfeng is investigated for suspected serious violations."),
    ("UKRAINE", "Ukraine hits missile-fuel plant",
     "Drones and missiles strike a plant making cruise-missile fuel."),
]

# (pin number, label for the map legend) -- coordinates are in the source
# map's 1280x650 pixels; see PINS below for the matching coordinates.
LEGEND = [
    (1, "Gaza City: Hamas chief killed"),
    (2, "Jerusalem: Eisenkot deadline"),
    (3, "Doha: Forum; Guterres award"),
    (4, "Strait of Hormuz: tankers burn"),
    (5, "Farasan, Red Sea: port hit"),
    (6, "Reko Diq: 8 hostages killed"),
    (7, "Fujian: tunnel fire, 26 dead"),
    (8, "Kyiv: missiles hit capital"),
    (9, "Zaporizhzhia: 6 killed"),
    (10, "Banjul & Bargny: vote; boat tragedy"),
    (11, "Sao Miguel: flash floods"),
    (12, "Abu Dhabi: F1 finale"),
    (13, "Washington: Schumer quits"),
    (14, "Manila: water cannon row"),
    (15, "Sydney: Meta teen ban"),
    (16, "Pyongyang: Kim hails China year"),
]

PINS = {  # number -> (longitude, latitude) of the story's place
    1: (34.47, 31.50), 2: (35.21, 31.77), 3: (51.53, 25.29),
    4: (56.50, 26.60), 5: (42.10, 16.70), 6: (61.90, 29.10),
    7: (120.20, 27.30), 8: (30.52, 50.45), 9: (35.14, 47.84),
    10: (-16.58, 13.45), 11: (-25.67, 37.74), 12: (54.38, 24.45),
    13: (-77.04, 38.90), 14: (120.98, 14.60), 15: (151.21, -33.87),
    16: (125.75, 39.03),
}

# Small display nudges (panel pixels) so neighbouring pins do not merge,
# and so coastal pins sit on the coast as the map is drawn.
NUDGE = {1: (-7, 5), 2: (6, -10), 3: (-14, -2), 4: (0, -10), 6: (10, -2),
          12: (1, 11), 8: (2, 4), 9: (16, 2), 7: (-8, 0), 13: (-12, -6),
          14: (-6, 0), 16: (10, -2)}


def robinson(lon, lat):
    """Robinson projection pixel on the 1280x650 source map.

    The blank map is a Robinson world map that fills its frame: half-width
    0.8487*R*pi and half-height 1.3523*R with R = 1280 / (2*0.8487*pi).
    X/Y come from the standard Robinson table (Snyder), interpolated.
    """
    import math
    xs = [1.0000, 0.9986, 0.9954, 0.9900, 0.9822, 0.9730, 0.9600, 0.9427,
          0.9216, 0.8962, 0.8679, 0.8350, 0.7986, 0.7597, 0.7186, 0.6732,
          0.6213, 0.5722, 0.5322]
    ys = [0.0000, 0.0620, 0.1240, 0.1860, 0.2480, 0.3100, 0.3720, 0.4340,
          0.4958, 0.5571, 0.6176, 0.6769, 0.7346, 0.7903, 0.8435, 0.8936,
          0.9394, 0.9761, 1.0000]

    def interp(table, a):
        a = min(abs(a), 90.0)
        i = int(a // 5)
        if i >= 18:
            return table[18]
        f = (a - i * 5) / 5.0
        return table[i] * (1 - f) + table[i + 1] * f

    r = 1280.0 / (2 * 0.8487 * math.pi)
    x = 640.0 + 0.8487 * r * math.radians(lon) * interp(xs, lat)
    y = 325.0 - 1.3523 * r * interp(ys, lat) * (1 if lat >= 0 else -1)
    return x, y

TIMELINE = [  # (UTC time, event) -- all times as reported on 6 Dec 2026
    ("03:00", "Gaza strike"),
    ("06:54", "Meta report"),
    ("10:09", "Schumer quits"),
    ("11:20", "Saudi operation"),
    ("14:56", "Gambia: Barrow 38.8%"),
    ("22:00", "Eisenkot deadline"),
]

NUMBERS = "26 dead in Fujian  \u2022  8 hostages killed in Balochistan  \u2022  600,000+ Russian troops killed  \u2022  Bitcoin $44,341  \u2022  1,536,000 teen accounts barred"


# ---------------------------------------------------------------- drawing
def draw_page():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ------------------------------------------------------
    rule(d, 26, 18, 998, 2)
    f_kicker = font(SANS_B, 11)
    kick = "A NEWSPAPER OF ONE DAY  \u2022  SUNDAY EDITION  \u2022  No. 340"
    d.text((26, 26), kick, font=f_kicker, fill=GREY)
    d.text((998, 26), "ONE DAY. ONE PAGE.", font=f_kicker, fill=GREY,
           anchor="ra")
    f_title = font(SERIF, 54)
    d.text((512, 44), "THE WORLD IN ONE DAY", font=f_title, fill=INK,
           anchor="ma")
    # red date bar
    d.rectangle([26, 104, 998, 138], fill=RED)
    f_date = font(SERIF, 26)
    d.text((40, 110), "SUNDAY 6 DECEMBER 2026", font=f_date, fill=(255, 255, 255))
    f_bar = font(SANS_B, 12)
    d.text((984, 115), "30 STORIES  \u2022  16 PLACES  \u2022  6 CONTINENTS",
           font=f_bar, fill=(255, 255, 255), anchor="ra")
    rule(d, 26, 146, 998, 1)

    # ---- lead stories --------------------------------------------------
    y = 154
    f_ltag = font(SANS_B, 11)
    f_lhead = font(SERIF, 22)
    f_lsum = font(SANS, 12)
    tag, head, summ = LEADS[0]
    d.text((26, y), tag, font=f_ltag, fill=RED)
    y += 16
    lines = wrap(d, head, f_lhead, 972)
    for ln in lines:
        d.text((26, y), ln, font=f_lhead, fill=INK)
        y += 26
    for ln in wrap(d, summ, f_lsum, 972):
        d.text((26, y), ln, font=f_lsum, fill=INK)
        y += 16
    y += 4
    rule(d, 26, y, 998, 1)
    y += 8
    # two half-width leads
    f_hhead = font(SERIF, 15)
    f_hsum = font(SANS, 11)
    col_w = 476
    tops = []
    for i, (tag, head, summ) in enumerate(LEADS[1:]):
        x = 26 + i * (col_w + 20)
        yy = y
        d.text((x, yy), tag, font=f_ltag, fill=RED)
        yy += 15
        for ln in wrap(d, head, f_hhead, col_w):
            d.text((x, yy), ln, font=f_hhead, fill=INK)
            yy += 18
        for ln in wrap(d, summ, f_hsum, col_w):
            d.text((x, yy), ln, font=f_hsum, fill=INK)
            yy += 14
        tops.append(yy)
    y = max(tops) + 6
    rule(d, 26, y, 998, 2)
    y += 10

    # ---- map + legend --------------------------------------------------
    f_sec = font(SANS_B, 12)
    d.text((26, y), "WHERE THE DAY HAPPENED", font=f_sec, fill=NAVY)
    d.text((998, y), "EVERY PIN IS A STORY BELOW",
           font=font(SANS_B, 10), fill=GREY, anchor="ra")
    y += 18
    map_top = y
    # source map: 1280x650 Robinson blank map (public domain, Wikimedia).
    src = Image.open(os.path.join(HERE, "worldmap.png")).convert("RGBA")
    # crop out most of Antarctica and the far north, keep the inhabited world
    crop = src.crop((0, 55, 1280, 470))  # 1280 x 415
    map_w, map_h = 624, 202
    m = crop.resize((map_w, map_h), Image.LANCZOS)
    panel = Image.new("RGB", (map_w + 12, map_h + 12), OCEAN)
    panel.paste(m, (6, 6), m)
    img.paste(panel, (26, map_top))
    d2 = ImageDraw.Draw(img)
    # pins: number -> position inside the resized crop
    sx = map_w / 1280.0
    sy = map_h / 415.0
    f_pin = font(SANS_B, 9)
    for num, (lon, lat) in sorted(PINS.items()):
        px, py = robinson(lon, lat)
        cx = 26 + 6 + int(px * sx)
        cy = map_top + 6 + int((py - 55) * sy)
        dx, dy = NUDGE.get(num, (0, 0))
        if (dx, dy) != (0, 0):
            d2.line([(cx, cy), (cx + dx, cy + dy)], fill=(255, 255, 255),
                    width=1)
            cx, cy = cx + dx, cy + dy
        r = 8
        d2.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED,
                   outline=(255, 255, 255), width=1)
        label = str(num)
        tw = d2.textlength(label, font=f_pin)
        d2.text((cx - tw / 2, cy - 5), label, font=f_pin,
                fill=(255, 255, 255))
    map_bottom = map_top + map_h + 12
    # legend sidebar, right of the map
    lx = 26 + map_w + 12 + 16
    lw = 998 - lx
    f_leg = font(SANS, 10)
    ly = map_top + 1
    for num, label in LEGEND:
        d2.ellipse([lx, ly + 1, lx + 11, ly + 12], fill=RED)
        d2.text((lx + 5.5, ly + 1), str(num), font=font(SANS_B, 8),
                fill=(255, 255, 255), anchor="ma")
        d2.text((lx + 16, ly), label, font=f_leg, fill=INK)
        ly += 13
    # numbers strip under the map
    f_num = font(SANS_B, 10)
    d.text((26, map_bottom + 4), NUMBERS, font=f_num, fill=NAVY)
    y = map_bottom + 22
    rule(d, 26, y, 998, 2)
    y += 6

    # ---- story grid: 3 columns x 9 rows -------------------------------
    d.text((26, y), "THE DAY IN BRIEF", font=f_sec, fill=NAVY)
    d.text((998, y), "ALL 27 STORIES DATED 6 DECEMBER 2026",
           font=font(SANS_B, 10), fill=GREY, anchor="ra")
    y += 16
    grid_top = y
    col_w = 308
    gap_x = 20
    row_h = 38
    f_tag = font(SANS_B, 9)
    f_head = font(SANS_B, 12)
    f_sum = font(SANS, 9)
    for i, (tag, head, summ) in enumerate(GRID):
        col, row = i % 3, i // 3
        x = 26 + col * (col_w + gap_x)
        yy = grid_top + row * row_h
        d.text((x, yy), tag, font=f_tag, fill=RED)
        yy += 11
        d.text((x, yy), fit_one_line(d, head, f_head, col_w),
               font=f_head, fill=INK)
        yy += 14
        d.text((x, yy), fit_one_line(d, summ, f_sum, col_w),
               font=f_sum, fill=(50, 50, 50))
        if col < 2:
            d.line([(x + col_w + 10, grid_top + row * row_h + 2),
                    (x + col_w + 10, grid_top + (row + 1) * row_h - 6)],
                   fill=LIGHT, width=1)
    y = grid_top + 9 * row_h + 2
    rule(d, 26, y, 998, 1)
    y += 6

    # ---- UTC timeline (one line) ----------------------------------------
    d.text((26, y), "THE DAY IN UTC  ", font=f_sec, fill=NAVY)
    tx = 26 + d.textlength("THE DAY IN UTC  ", font=f_sec)
    f_tl = font(SANS_B, 10)
    f_tle = font(SANS, 10)
    for t, ev in TIMELINE:
        d.text((tx, y), t, font=f_tl, fill=RED)
        tx += d.textlength(t, font=f_tl) + 5
        d.text((tx, y), ev, font=f_tle, fill=INK)
        tx += d.textlength(ev, font=f_tle) + 16
    y += 16
    rule(d, 26, y, 998, 2)
    y += 5

    # ---- footer ---------------------------------------------------------
    f_foot = font(SANS, 9)
    foot = ("Sources: AP, Reuters, The New York Times, Xinhua, Al Jazeera, "
            "Wall Street Journal, CNN, AFP. Every story happened, or was "
            "first reported, on 6 December 2026; claims by parties to a "
            "conflict are labelled as such. Compiled 6 December 2026.")
    for ln in wrap(d, foot, f_foot, 972):
        d.text((26, y), ln, font=f_foot, fill=GREY)
        y += 11
    return img, y


def main():
    out = os.environ.get("ENTRY_PNG", os.path.join(HERE, "entry.png"))
    img, final_y = draw_page()
    assert final_y <= 1016, f"layout overflow: final y={final_y}"
    img.save(out, format="PNG", optimize=True)
    print("wrote", out, img.size, "final y:", final_y)


if __name__ == "__main__":
    main()
