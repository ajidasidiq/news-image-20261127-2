"""Draw the front page for Friday 27 November 2026.

Fresh Pillow drawing, written for the news-image-20261127 bounty.
No network, no downloaded assets: flat shapes and system fonts only.
Run:  python3 build_poster.py   -> writes entry.png (1024x1024, < 1 MiB)
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 243, 230)
INK = (20, 20, 20)
RED = (158, 27, 27)
NAVY = (30, 58, 95)
GOLD = (201, 162, 39)
GREY = (90, 86, 78)
RULE = (60, 58, 52)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines."""
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, color, max_w, leading):
    lines = wrap(draw, text, fnt, max_w)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=color)
        y += leading
    return y


def hline(draw, x0, x1, y, width=2, color=RULE):
    draw.line([(x0, y), (x1, y)], fill=color, width=width)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
M = 36  # margin

# ---- Masthead -------------------------------------------------------
d.text((W // 2, 34), "THE WORLD IN ONE DAY", font=font(SERIF_B, 56),
       fill=INK, anchor="ma")
hline(d, M, W - M, 108, 3)
d.text((W // 2, 122), "FRIDAY, 27 NOVEMBER 2026", font=font(SANS_B, 30),
       fill=RED, anchor="ma")
d.text((W // 2, 160), "One day. One page. The news that mattered.",
       font=font(SERIF, 20), fill=GREY, anchor="ma")
hline(d, M, W - M, 196, 3)

# ---- Lead story: EU / Ukraine ---------------------------------------
y = 214
d.text((M, y), "BRUSSELS  •  EUROPE", font=font(SANS_B, 17), fill=RED)
y += 28
lead_head = "EU leaders fail to agree\n\u20ac45bn Ukraine loan"
for ln in lead_head.split("\n"):
    d.text((M, y), ln, font=font(SERIF_B, 46), fill=INK)
    y += 56
y += 6
y = para(d, M, y,
         "Twelve hours of talks end with no deal on the 2028\u20132034 "
         "budget. Twenty-four states backed the loan for 2027, but "
         "leaders go home and try again in December.",
         font(SANS, 20), INK, 600, 27)

# Gold callout panel on the right of the lead
px0, py0, px1, py1 = 692, 214, W - M, 428
d.rectangle([px0, py0, px1, py1], outline=GOLD, width=3)
d.text(((px0 + px1) // 2, py0 + 26), "\u20ac45bn", font=font(SERIF_B, 58),
       fill=NAVY, anchor="ma")
d.text(((px0 + px1) // 2, py0 + 100), "LOAN FOR UKRAINE",
       font=font(SANS_B, 16), fill=RED, anchor="ma")
para(d, px0 + 18, py0 + 132,
     "Backed by 24 states for 2027 \u2014 but no final decision until "
     "December.",
     font(SANS, 16), INK, px1 - px0 - 36, 22)

hline(d, M, W - M, 452, 2)

# ---- Two-column story grid ------------------------------------------
def story(x, y, w, kicker, head, body, head_size=27):
    d.text((x, y), kicker, font=font(SANS_B, 16), fill=RED)
    y += 26
    y = para(d, x, y, head, font(SERIF_B, head_size), INK, w, head_size + 6)
    y += 4
    y = para(d, x, y, body, font(SANS, 17), INK, w, 23)
    return y

col_w = (W - 2 * M - 28) // 2
rx = M + col_w + 28

y1 = story(M, 472, col_w,
           "GULF OF OMAN  •  CONFLICT",
           "US disables second ship in Iran port blockade",
           "A Palau-flagged merchant vessel is stopped as tanker "
           "attacks push Brent crude near $97 a barrel.")
y2 = story(rx, 472, col_w,
           "YEMEN  •  SAUDI ARABIA",
           "Houthi strike hits Saudi refinery; one worker killed",
           "Aramco\u2019s Jazan plant is hit and partly halted. "
           "Saudi-led jets strike Sanaa in reply.")
hline(d, M, W - M, 660, 1, color=(180, 175, 165))

y3 = story(M, 678, col_w,
           "UKRAINE  •  WAR",
           "Russia fires 155 drones in a single night",
           "Air defences shoot down 110. Strikes hit 27 sites and "
           "kill one person in Zaporizhzhia.")
y4 = story(rx, 678, col_w,
           "UNITED STATES  •  WEATHER",
           "Thanksgiving storm cuts power to 900,000",
           "Floods and high winds batter the East Coast. New York\u2019s "
           "Macy\u2019s parade is put off to Saturday.")
hline(d, M, W - M, 856, 1, color=(180, 175, 165))

# ---- Full-width story: Congo ----------------------------------------
y = 868
d.text((M, y), "CONGO  •  HEALTH", font=font(SANS_B, 16), fill=RED)
y += 26
d.text((M, y), "Ebola outbreak passes 12,000 cases",
       font=font(SERIF_B, 27), fill=INK)
y += 36
para(d, M, y,
     "5,904 dead in the second-largest outbreak on record, as "
     "fighting in Ituri forces responders out.",
     font(SANS, 16), INK, W - 2 * M, 22)

# ---- Also today strip -------------------------------------------------
d.rectangle([0, 956, W, 1024], fill=NAVY)
d.text((M, 966), "ALSO TODAY:", font=font(SANS_B, 16), fill=GOLD)
para(d, M, 988,
     "New Zealand hung parliament \u2014 coalition 65 of 130 seats, one "
     "short  \u2022  Spain votes Sunday, conservatives ahead  \u2022  Shanghai "
     "stocks jump 3.74% after Beijing pledges support",
     font(SANS, 14), (240, 240, 235), W - 2 * M, 18)

img.save("entry.png", optimize=True)
print("wrote entry.png", img.size)
