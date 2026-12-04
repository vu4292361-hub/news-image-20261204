#!/usr/bin/env python3
"""Draw the 4 December 2026 world-news front page (1024x1024 PNG).

Pure code drawing with Pillow + DejaVu fonts. No network, no randomness,
no clock: two runs produce byte-identical output.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
MARGIN = 44
FONT_DIR = "/usr/share/fonts/truetype/dejavu/"

serif_b = lambda s: ImageFont.truetype(FONT_DIR + "DejaVuSerif-Bold.ttf", s)
serif = lambda s: ImageFont.truetype(FONT_DIR + "DejaVuSerif.ttf", s)
sans_b = lambda s: ImageFont.truetype(FONT_DIR + "DejaVuSans-Bold.ttf", s)
sans = lambda s: ImageFont.truetype(FONT_DIR + "DejaVuSans.ttf", s)

INK = (18, 18, 18)
PAPER = (250, 247, 238)
RULE = (120, 110, 95)
ACCENT = (158, 27, 24)
MUTED = (90, 84, 72)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def wrap(draw, text, font, width):
    """Greedy word wrap measured in pixels (no mid-word cuts)."""
    out = []
    for para in text.split("\n"):
        words = para.split()
        if not words:
            out.append("")
            continue
        line = words[0]
        for w in words[1:]:
            trial = line + " " + w
            if draw.textlength(trial, font=font) <= width:
                line = trial
            else:
                out.append(line)
                line = w
        out.append(line)
    return out


def para(draw, x, y, text, font, fill, width, leading):
    for ln in wrap(draw, text, font, width):
        draw.text((x, y), ln, font=font, fill=fill)
        y += leading
    return y


def rule(y, weight=2):
    d.line([(MARGIN, y), (W - MARGIN, y)], fill=RULE, width=weight)
    return y + weight + 8


# ---- masthead ----
y = 34
d.text((W // 2, y), "THE WORLD IN ONE PAGE", font=serif_b(58),
       fill=INK, anchor="ma")
y += 62
y = rule(y, 3)
d.text((MARGIN, y), "FRIDAY, 4 DECEMBER 2026", font=sans_b(21), fill=INK)
d.text((W - MARGIN, y), "WORLD NEWS  •  ONE PAGE  •  SEVEN STORIES",
       font=sans_b(21), fill=MUTED, anchor="ra")
y += 30
y = rule(y, 2)

# ---- lead story ----
y = para(d, MARGIN, y + 4,
         "SENATE GRILLS NVIDIA CHIEF",
         serif_b(64), INK, W - 2 * MARGIN, 70)
y = para(d, MARGIN, y - 6,
         "OVER CHINA CHIPS",
         serif_b(64), INK, W - 2 * MARGIN, 70)
y = para(d, MARGIN, y + 2,
         "Jensen Huang faces a fiery hearing in Washington as senators press him on "
         "export-controlled AI chips reported to have reached China. Huang says he "
         "answered truthfully; senators accuse him of misleading the public.",
         serif(25), INK, W - 2 * MARGIN, 33)
y += 8
y = rule(y, 2)

# ---- secondary stories: two columns ----
stories = [
    ("KYIV UNDER FIRE",
     "Russian strikes hit a shopping centre in Kyiv in a fresh wave of deadly "
     "attacks across Ukraine, killing civilians and wrecking the city's cultural heart."),
    ("STRONGEST EL NIÑO ON RECORD",
     "The UN says the strongest El Niño ever recorded is set to peak in "
     "December and January, with extreme weather expected worldwide."),
    ("NORWAY OUSTS NOBEL CHAIR",
     "Norway's ruling party removes the Nobel Peace Prize committee chair in a "
     "rare move, shaking the body that picks the peace laureate."),
    ("INDIA PASSES WOMEN'S SEATS BILL",
     "Both houses of India's parliament pass bills on women's reservation and "
     "delimitation, clearing the way for reserved seats in legislatures."),
    ("UN SEEKS $2.8BN FOR AFRICA",
     "The UN appeals for $2.8 billion to tackle famine and malnutrition as hunger "
     "deepens across the Horn of Africa."),
    ("TRUMP ISSUES 63 PARDONS",
     "President Trump issues 63 pardons and commutations, including a posthumous "
     "pardon for heavyweight great Joe Louis."),
]

col_w = (W - 2 * MARGIN - 28) // 2
x0 = MARGIN
x1 = MARGIN + col_w + 28
top = y
for i, (kick, body) in enumerate(stories):
    x = x0 if i % 2 == 0 else x1
    yy = top + (i // 2) * 150
    d.text((x, yy), kick, font=sans_b(22), fill=ACCENT)
    yy = para(d, x, yy + 30, body, serif(21), INK, col_w, 27)
    if i % 2 == 0:
        d.line([(x1 - 14, top), (x1 - 14, top + 3 * 150 - 14)],
               fill=RULE, width=1)

y = top + 3 * 150 - 4
y = rule(y, 2)
d.text((MARGIN, y + 2),
       "Sources checked 4 Dec 2026: BBC, NBC News, The Daily Jagran, Jagran Josh, "
       "UN/WMO. All facts from same-day reporting.",
       font=sans(16), fill=MUTED)
d.text((MARGIN, y + 26),
       "Drawn entirely in code — no AI image generation, so no garbled text.",
       font=sans(16), fill=MUTED)

img.save("entry.png", format="PNG", optimize=True)
print("saved entry.png", img.size)
