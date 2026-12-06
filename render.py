# Renders entry.png for news-image-20261206 (1024x1024, 49 stories).
# Layout is a rebuild of the v1 design with the v2 revision fixes:
#  - headline boxes compacted (196 -> 156 px): the v1 boxes had ~40 px of
#    dead white space between headline and subtext; the subtext now sits
#    right under the headline instead of being pinned to the box bottom.
#  - brief grid moved up and cards made taller (62 -> 67 px) so 3-line
#    cards get breathing room; a card whose text still wraps to 3 lines
#    shrinks its body font 12.5 -> 11.5 px instead of clipping.
#  - football strip and footer keep the v1 positions (divider y 889).
# All 49 stories were verified against 6 Dec 2026 reporting (Reuters, AP,
# BBC, CNN, The Times, Nature, AA and others); see REVISION.md.
# Deterministic: same input -> same bytes (no timestamps, no randomness).

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
NAVY = (10, 31, 60)
GOLD = (232, 165, 28)
RED = (192, 57, 43)
ORANGE = (183, 121, 31)
TEAL = (14, 124, 107)
BLUE = (36, 113, 163)
PURPLE = (125, 60, 152)
INK = (26, 26, 26)
GRAY = (90, 90, 90)
HEAD_BG = (242, 244, 247)
CARD_BORDER = (211, 218, 224)
RULE = (200, 208, 214)

LIB = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
LIB_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = f"{cur} {w}".strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


HEADLINES = [
    ("EXECUTION", RED, "US executes Fort Hood gunman by firing squad",
     "Nidal Hasan, who killed 13 in 2009, is the first US military execution in 65 years."),
    ("GULF ON EDGE", ORANGE, "F-16 goes down over the Strait of Hormuz",
     "Pilot rescued; fires aboard five oil tankers; a missile aimed at Riyadh is shot down."),
    ("MARKETS", TEAL, "Bitcoin falls below $42,000",
     "First time in three years \u2014 as US stocks prepare to trade 23 hours a day."),
]

# (category, colour, text) in reading order, 5 columns x 8 rows.
BRIEFS = [
    ("WORLD", RED, "Gaza braces for new storm after earlier ones hit 220,000 people"),
    ("WORLD", RED, "Ukraine hits Redkino chemical plant in Tver, a cruise-missile fuel site"),
    ("WORLD", RED, "CIA chief: US needs no peace deal with Iran as blockade tightens"),
    ("WORLD", RED, "CIA: team behind Venezuela raid now tasked with the \u201cCuba problem\u201d"),
    ("WORLD", RED, "Saudi coalition answers Houthi threat to Riyadh"),
    ("WORLD", RED, "Pakistan: 8 hostages die in Reko Diq mine attack; gunmen killed"),
    ("WORLD", RED, "UK spy chief: 600,000+ Russian troops killed in Ukraine"),
    ("WORLD", RED, "Five dead in blast at a Russian nuclear centre"),
    ("WORLD", RED, "China stages its largest air force exercise"),
    ("WORLD", RED, "Zelenskyy meets US forces chief, warns of new Russian strikes"),
    ("WORLD", RED, "UN: record 1.5m displaced in Haiti; church attacks condemned"),
    ("WORLD", RED, "SpaceX pushes Eutelsat launch of 32 satellites to Monday"),
    ("USA", BLUE, "Trump: firms not building in US face 300% tariffs"),
    ("USA", BLUE, "Trump names Mike Waltz press secretary from Jan 1"),
    ("USA", BLUE, "Ex-adviser John Bolton jailed 6 months over classified diaries"),
    ("USA", BLUE, "Judge lets Trump close Kennedy Center \u2014 not demolish it yet"),
    ("USA", BLUE, "Second judge blocks Trump\u2019s giant arch plan"),
    ("USA", BLUE, "Trump renames California forest after John Wayne"),
    ("USA", BLUE, "ICE officer shoots man in San Antonio; victim critical"),
    ("USA", BLUE, "New Yorkers march for chef Jacky Liang, killed in subway attack"),
    ("TECH", TEAL, "Nvidia delays filing over control lapses \u2014 first in 20 years"),
    ("TECH", TEAL, "TSMC breaks ground on 5th Arizona fab; Trump attends"),
    ("TECH", TEAL, "US stocks to trade 23 hours a day from tonight"),
    ("TECH", TEAL, "China tested satellite missile interception \u2014 Reuters"),
    ("TECH", TEAL, "Anthropic, OpenAI: AI found crypto flaws; post-quantum rush"),
    ("TECH", TEAL, "Alibaba releases Qwen4 open model with 1M-token context"),
    ("TECH", TEAL, "OpenAI claims AI proved the Poincar\u00e9 conjecture"),
    ("TECH", TEAL, "FBI: AI helping hackers automate attacks on US targets"),
    ("TECH", TEAL, "US approved ~900,000 AI chips for China in six months"),
    ("TECH", TEAL, "Taiwan premier blocks NT$1tn spending for 11th time"),
    ("TECH", TEAL, "NeurIPS 2026, the big AI conference, opens in Sydney"),
    ("WORLD", RED, "Henna joins UNESCO heritage list; India\u2019s total now 17"),
    ("WORLD", RED, "Australia heatwave: 40\u00b0C+ and fire warnings in the east"),
    ("SPORT", PURPLE, "Sixers win WBBL title in dramatic finish"),
    ("SPORT", PURPLE, "Gukesh draws Game 8; Sindarov leads world chess 5\u20133"),
    ("WORLD", RED, "China tunnel fire kills 26 after truck blaze"),
    ("WORLD", RED, "India, Canada advance trade pact talks ahead of Modi visit"),
    ("WORLD", RED, "Modi to visit Canada Dec 11\u201312 to seal trade deal"),
    ("USA", BLUE, "Flu surging across US, driven by holiday gatherings"),
    ("WORLD", RED, "Brazil\u2019s Lula has cancerous skin lesion removed"),
]

FOOTBALL = [
    "Brentford 1\u20131 Man City", "Chelsea 3\u20130 Liverpool", "Man Utd 3\u20131 Coventry",
    "Bournemouth 0\u20132 Hull", "Leeds 2\u20131 Ipswich", "Aston Villa 3\u20133 C. Palace",
]


def render(path):
    im = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(im)

    # Header
    d.rectangle([0, 0, W, 86], fill=NAVY)
    d.text((16, 14), "SUNDAY 6 DECEMBER 2026", font=font(LIB_B, 38), fill="white")
    d.text((16, 60), "THE WORLD IN ONE IMAGE", font=font(LIB_B, 15), fill=GOLD)
    pill = "49 STORIES"
    pf = font(LIB_B, 15)
    pw = d.textlength(pill, font=pf) + 28
    d.rounded_rectangle([W - 16 - pw, 22, W - 16, 56], radius=17, fill=GOLD)
    d.text((W - 16 - pw + 14, 30), pill, font=pf, fill=NAVY)
    d.rectangle([0, 86, W, 91], fill=GOLD)

    # Headline boxes (compact: 156 px tall, subtext under headline)
    bw, gap = 325, 8
    for i, (kick, col, head, sub) in enumerate(HEADLINES):
        x = 16 + i * (bw + gap)
        y, bh = 102, 156
        d.rounded_rectangle([x, y, x + bw, y + bh], radius=4, fill=HEAD_BG,
                            outline=CARD_BORDER, width=1)
        d.rectangle([x + 1, y + 1, x + bw - 1, y + 7], fill=col)
        d.text((x + 12, y + 16), kick, font=font(LIB_B, 13), fill=col)
        hf = font(LIB_B, 25)
        lines = wrap(d, head, hf, bw - 24)
        ly = y + 38
        for ln in lines[:2]:
            d.text((x + 12, ly), ln, font=hf, fill=INK)
            ly += 30
        sf = font(LIB, 14)
        slines = wrap(d, sub, sf, bw - 24)
        sy = ly + 10
        for ln in slines:
            d.text((x + 12, sy), ln, font=sf, fill=GRAY)
            sy += 18

    # Section header
    d.text((16, 272), "THE DAY IN BRIEF", font=font(LIB_B, 21), fill=NAVY)
    d.line([218, 283, 1008, 283], fill=RULE, width=2)

    # Brief grid: 5 cols x 8 rows, cards 192x67
    cw, ch, cgx, cgy = 192, 67, 8, 8
    for idx, (cat, col, text) in enumerate(BRIEFS):
        r, c = divmod(idx, 5)
        x = 16 + c * (cw + cgx)
        y = 292 + r * (ch + cgy)
        d.rounded_rectangle([x, y, x + cw, y + ch], radius=4, fill="white",
                            outline=CARD_BORDER, width=1)
        d.text((x + 10, y + 8), cat, font=font(LIB_B, 11), fill=col)
        # body: 13 px; shrink to 12 px if it still wraps to 3 lines
        bf = font(LIB, 13)
        lines = wrap(d, text, bf, cw - 20)
        if len(lines) > 2:
            bf = font(LIB, 12)
            lines = wrap(d, text, bf, cw - 20)
        ly = y + 24
        for ln in lines[:3]:
            d.text((x + 10, ly), ln, font=bf, fill=INK)
            ly += 15 if bf.size == 13 else 14

    # Football strip
    d.line([16, 889, 1008, 889], fill=RULE, width=2)
    d.text((16, 898), "SATURDAY'S FOOTBALL", font=font(LIB_B, 21), fill=NAVY)
    fbw, fbgap = 158, 9
    for i, res in enumerate(FOOTBALL):
        x = 16 + i * (fbw + fbgap)
        y = 923
        d.rounded_rectangle([x, y, x + fbw, y + 34], radius=4, fill="white",
                            outline=CARD_BORDER, width=1)
        f = font(LIB_B, 11)
        while d.textlength(res, font=f) > fbw - 12 and f.size > 8:
            f = font(LIB_B, f.size - 1)
        d.text((x + (fbw - d.textlength(res, font=f)) / 2, y + 10), res,
               font=f, fill=INK)
    d.text((16, 965), "Arsenal visit Spurs in the north London derby today.",
           font=font(LIB, 14), fill=GRAY)

    # Footer
    d.rectangle([0, 988, W, H], fill=NAVY)
    d.text((16, 1000), "49 stories  \u2022  Sources: Reuters, AP, BBC, CNN, The Times, Nature, AA  \u2022  6 December 2026",
           font=font(LIB, 13), fill="white")

    im.save(path, "PNG")
    return path


if __name__ == "__main__":
    import sys
    render(sys.argv[1] if len(sys.argv) > 1 else "entry.png")
    print("rendered")
