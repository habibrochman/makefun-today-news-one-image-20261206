#!/usr/bin/env python3
"""Render the front page for 'Today's News in One Image', 6 Dec 2026.

Deterministic: fixed fonts, fixed layout, no randomness, no network.
Output: entry.png, 1024x1024, <= 1 MiB.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (250, 246, 238)
INK = (24, 24, 22)
RED = (158, 28, 24)
BLUE = (28, 62, 110)
GREY = (92, 88, 80)
CARD_BG = (255, 255, 255)
RULE = (180, 172, 156)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap by pixel width; returns list of lines."""
    lines = []
    for para in text.split("\n"):
        words = para.split()
        cur = ""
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


def draw_hero(d):
    """Flat editorial illustration: Reko Diq desert mine at dusk. No text."""
    x0, y0, x1, y1 = 24, 116, 1000, 276
    # sky gradient
    for i in range(y1 - y0):
        t = i / (y1 - y0)
        r = int(246 - 40 * t)
        g = int(214 - 60 * t)
        b = int(164 - 30 * t)
        d.line([(x0, y0 + i), (x1, y0 + i)], fill=(r, g, b))
    # sun
    d.ellipse([884, 128, 950, 194], fill=(255, 214, 130))
    d.ellipse([896, 140, 938, 182], fill=(255, 232, 170))
    # flat clouds
    for cx0, cy0, cw0 in [(120, 132, 90), (330, 126, 70), (700, 138, 80)]:
        d.ellipse([cx0, cy0, cx0 + cw0, cy0 + 14], fill=(252, 240, 220))
        d.ellipse([cx0 + 14, cy0 - 6, cx0 + cw0 - 14, cy0 + 10], fill=(252, 240, 220))
    # birds
    for bx, by in [(420, 140), (445, 132), (760, 128)]:
        d.arc([bx, by, bx + 12, by + 8], 200, 340, fill=(60, 44, 30), width=2)
        d.arc([bx + 12, by, bx + 24, by + 8], 200, 340, fill=(60, 44, 30), width=2)
    # far mountains
    d.polygon([(24, 254), (180, 179), (330, 246), (470, 186), (640, 250),
               (800, 190), (1000, 242), (1000, 276), (24, 276)],
              fill=(122, 96, 78))
    d.polygon([(24, 276), (200, 212), (380, 268), (560, 216), (760, 272),
               (1000, 224), (1000, 276), (24, 276)], fill=(94, 72, 58))
    # open-pit mine terraces (left)
    cx, cy = 300, 276
    for k, (rw, rh, col) in enumerate([
            (225, 69, (176, 128, 84)),
            (180, 54, (150, 104, 66)),
            (135, 39, (126, 84, 52)),
            (90, 25, (102, 66, 40)),
            (45, 13, (78, 50, 30))]):
        d.pieslice([cx - rw, cy - rh, cx + rw, cy + rh], 180, 360, fill=col)
        d.arc([cx - rw, cy - rh, cx + rw, cy + rh], 180, 360, fill=(60, 40, 26), width=2)
    # haul road
    d.polygon([(cx - 195, 276), (cx - 45, 224), (cx - 30, 234), (cx - 180, 276)],
              fill=(214, 190, 150))
    # camp buildings (right)
    for bx, bw, bh in [(660, 70, 26), (740, 52, 20), (800, 84, 30)]:
        d.rectangle([bx, 276 - bh, bx + bw, 276], fill=(240, 232, 214))
        d.rectangle([bx, 276 - bh, bx + bw, 276 - bh + 4], fill=(158, 28, 24))
        for wx in range(bx + 8, bx + bw - 8, 16):
            d.rectangle([wx, 276 - bh + 8, wx + 8, 276 - bh + 14], fill=(40, 52, 70))
    # rescue vehicles near the camp: ambulance + truck
    # ambulance
    ax, ay = 600, 262
    d.rectangle([ax, ay, ax + 34, ay + 12], fill=(255, 255, 255))
    d.rectangle([ax + 24, ay - 6, ax + 34, ay + 12], fill=(255, 255, 255))
    d.rectangle([ax + 26, ay - 3, ax + 32, ay + 3], fill=(158, 28, 24))
    d.rectangle([ax + 2, ay + 4, ax + 8, ay + 10], fill=(40, 52, 70))
    d.ellipse([ax + 4, ay + 11, ax + 11, ay + 17], fill=(30, 30, 30))
    d.ellipse([ax + 23, ay + 11, ax + 30, ay + 17], fill=(30, 30, 30))
    # haul truck on the road
    tx, ty = 430, 258
    d.rectangle([tx, ty, tx + 40, ty + 12], fill=(214, 160, 60))
    d.rectangle([tx + 30, ty - 7, tx + 40, ty + 12], fill=(180, 130, 40))
    d.ellipse([tx + 5, ty + 11, tx + 12, ty + 17], fill=(30, 30, 30))
    d.ellipse([tx + 28, ty + 11, tx + 35, ty + 17], fill=(30, 30, 30))
    # second helicopter (smaller, left)
    hx2, hy2 = 180, 150
    d.rectangle([hx2 + 4, hy2 - 7, hx2 + 36, hy2 - 5], fill=(40, 40, 44))
    d.ellipse([hx2, hy2, hx2 + 34, hy2 + 11], fill=(40, 40, 44))
    d.polygon([(hx2 + 30, hy2 + 4), (hx2 + 62, hy2), (hx2 + 62, hy2 + 3), (hx2 + 31, hy2 + 8)],
              fill=(40, 40, 44))
    d.rectangle([hx2 + 9, hy2 + 11, hx2 + 12, hy2 + 19], fill=(40, 40, 44))
    d.rectangle([hx2 + 22, hy2 + 11, hx2 + 25, hy2 + 19], fill=(40, 40, 44))
    d.rectangle([hx2 + 5, hy2 + 19, hx2 + 29, hy2 + 21], fill=(40, 40, 44))
    # terrain texture: rocks and scrub on the foreground
    for rx, ry, rr in [(60, 268, 3), (120, 272, 2), (520, 270, 3), (580, 266, 2),
                       (940, 270, 3), (360, 272, 2), (700, 272, 2)]:
        d.ellipse([rx - rr, ry - rr, rx + rr, ry + rr], fill=(90, 66, 48))
    for sx, sy in [(90, 262), (500, 264), (920, 264), (250, 268)]:
        d.line([(sx, sy), (sx - 4, sy - 6)], fill=(90, 90, 40), width=2)
        d.line([(sx, sy), (sx + 4, sy - 6)], fill=(90, 90, 40), width=2)
        d.line([(sx, sy), (sx, sy - 7)], fill=(90, 90, 40), width=2)
    # watchtower
    d.rectangle([900, 224, 906, 276], fill=(60, 44, 30))
    d.rectangle([884, 212, 922, 226], fill=(60, 44, 30))
    d.rectangle([890, 217, 916, 223], fill=(255, 232, 170))
    # rescue helicopter silhouette
    hx, hy = 540, 148
    d.rectangle([hx + 6, hy - 10, hx + 52, hy - 8], fill=(40, 40, 44))  # rotor
    d.ellipse([hx, hy, hx + 48, hy + 16], fill=(40, 40, 44))  # body
    d.polygon([(hx + 42, hy + 6), (hx + 92, hy), (hx + 92, hy + 5), (hx + 44, hy + 11)],
              fill=(40, 40, 44))  # tail
    d.rectangle([hx + 88, hy - 8, hx + 92, hy + 2], fill=(40, 40, 44))  # tail fin
    d.rectangle([hx + 12, hy + 16, hx + 16, hy + 28], fill=(40, 40, 44))  # skid strut
    d.rectangle([hx + 32, hy + 16, hx + 36, hy + 28], fill=(40, 40, 44))
    d.rectangle([hx + 6, hy + 28, hx + 42, hy + 30], fill=(40, 40, 44))  # skid
    # ground line
    d.rectangle([x0, y1 - 2, x1, y1], fill=(60, 40, 26))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    f_mast = font(SERIF, 56)
    f_date = font(SANS_B, 17)
    f_kick = font(SANS_B, 15)
    f_lead_h = font(SERIF, 33)
    f_lead_b = font(SANS, 16)
    f_src = font(SANS, 12)
    f_card_k = font(SANS_B, 11)
    f_card_h = font(SANS_B, 15)
    f_card_b = font(SANS, 12)
    f_card_s = font(SANS, 10)
    f_foot = font(SANS, 11)

    # ---- masthead ----
    d.text((W // 2, 52), "THE SUNDAY LEDGER", font=f_mast, fill=INK, anchor="mm")
    d.line([(24, 92), (1000, 92)], fill=INK, width=3)
    d.line([(24, 97), (1000, 97)], fill=INK, width=1)
    d.text((24, 106), "SUNDAY, 6 DECEMBER 2026", font=f_date, fill=RED, anchor="lm")
    d.text((1000, 106), "WORLD NEWS IN ONE PAGE", font=f_date, fill=INK, anchor="rm")

    # ---- hero illustration ----
    draw_hero(d)
    d.rectangle([24, 116, 1000, 276], outline=INK, width=2)

    # ---- lead story ----
    y = 288
    d.text((24, y), "LEAD  \u2014  REKO DIQ, PAKISTAN", font=f_kick, fill=RED, anchor="lm")
    y += 28
    lead_head = "Siege ends at Reko Diq: 8 dead, 1,000 rescued"
    for ln in wrap(d, lead_head, f_lead_h, 976):
        d.text((24, y), ln, font=f_lead_h, fill=INK, anchor="lm")
        y += 38
    y += 2
    lead_body = ("Pakistan's special forces ended the siege at Barrick's Reko Diq "
                 "copper-gold mine on Saturday night. Eight people were killed \u2014 "
                 "three foreign workers and five Pakistanis \u2014 and all seven "
                 "attackers died; more than 1,000 staff were evacuated. The "
                 "Balochistan Liberation Front claimed the attack.")
    for ln in wrap(d, lead_body, f_lead_b, 976):
        d.text((24, y), ln, font=f_lead_b, fill=INK, anchor="lm")
        y += 20
    y += 2
    d.text((24, y), "Sources: CNN, Al Jazeera  \u00b7  6 Dec 2026", font=f_src, fill=GREY, anchor="lm")
    d.line([(24, 418), (1000, 418)], fill=RULE, width=1)

    # ---- story grid: 3 cols x 5 rows ----
    stories = [
        ("MARKETS", "Bitcoin crashes below $50,000",
         "Fell to about $42,000 on Saturday, its lowest since February 2024, "
         "as AI-encryption fears sparked $3.6bn of liquidations.",
         "Reuters, WSJ"),
        ("MIDDLE EAST", "F-16 down near Hormuz; pilot saved by drone boat",
         "Jet went down on 4 Dec; a Saronic drone boat pulled the pilot from the sea.",
         "WSJ, CNN"),
        ("USA", "Firing squad set for Fort Hood gunman",
         "Court cleared the way on 4 Dec; first US military execution since 1961.",
         "USA Today"),
        ("CHINA", "Tunnel fire in China kills 26",
         "A truck caught fire in the Jikeng tunnel late on 4 Dec; most victims "
         "were bus passengers trapped behind it.",
         "CCTV, Reuters"),
        ("AFRICA", "Gambia votes as Barrow seeks a third term",
         "1,146,474 voters cast marbles into drums on 5 Dec; results due Sunday.",
         "Reuters"),
        ("USA", "Bolton jailed for six months",
         "The former national security adviser was sentenced on 4 Dec for "
         "mishandling classified notes, and fined $2.25m.",
         "CNN, WSJ"),
        ("USA", "Waltz named White House press secretary",
         "Trump picked UN envoy Mike Waltz late on 4 Dec; he starts on "
         "1 Jan 2027.",
         "CNN"),
        ("USA", "Trump pardons Billie Holiday and Joe Louis",
         "Posthumous pardons in a 60+ clemency batch made public on 5 Dec.",
         "Reuters"),
        ("GAZA", "Storm floods 20,000 Gaza tents",
         "A winter storm swamped the camps; a Board of Peace force of up to "
         "500 troops is due in Gaza within 60 days.",
         "AP, Al Jazeera"),
        ("INDONESIA", "62 killed in Papua riots, police say",
         "Unrest since 1 Dec, sparked by a hoax; 69 hurt, 11,000 fled.",
         "AFP, Reuters"),
        ("INDONESIA", "Indonesia lines up a $194bn pipeline",
         "New Asia Forum in Bali closed on 4 Dec: $194bn of projects, 30+ deals.",
         "Caixin"),
        ("SPORT", "Gukesh survives; Sindarov still leads",
         "Game 9 drawn in 41 moves on 4 Dec; Sindarov leads 5.5\u20133.5. Game 10 today.",
         "FIDE, ANI"),
        ("ECONOMY", "US jobs stall: payrolls fall 6,000",
         "November payrolls fell 6,000, far below forecasts; the jobless rate eased to 4.0%.",
         "Reuters, BLS"),
        ("UKRAINE", "West presses Russia to name a talks date",
         "The US, EU, NATO and Ukraine said on 4 Dec they are 'fully prepared' for peace talks.",
         "AFP"),
        ("CUBA", "Storm sinks cargo ship off Cuba",
         "A storm sank a ship carrying 208 containers; two crew died, one is missing, goods washed ashore.",
         "weather.com"),
    ]

    cw, ch, gx, gy = 312, 109, 20, 6
    x0, y0 = 24, 428
    for i, (kick, head, body, src) in enumerate(stories):
        cx = x0 + (i % 3) * (cw + gx)
        cy = y0 + (i // 3) * (ch + gy)
        d.rectangle([cx, cy, cx + cw, cy + ch], fill=CARD_BG, outline=RULE, width=1)
        d.rectangle([cx, cy, cx + cw, cy + 3], fill=RED)
        tx = cx + 10
        ty = cy + 9
        d.text((tx, ty), kick, font=f_card_k, fill=RED, anchor="lm")
        ty += 16
        for ln in wrap(d, head, f_card_h, cw - 20)[:2]:
            d.text((tx, ty), ln, font=f_card_h, fill=INK, anchor="lm")
            ty += 18
        ty += 2
        # body lines must fit above the source line: budget by remaining space
        src_y = cy + ch - 10
        max_body = max(1, (src_y - 6 - ty) // 15)
        for ln in wrap(d, body, f_card_b, cw - 20)[:max_body]:
            d.text((tx, ty), ln, font=f_card_b, fill=INK, anchor="lm")
            ty += 15
        d.text((tx, src_y), "Source: %s  \u00b7  6 Dec 2026" % src,
               font=f_card_s, fill=GREY, anchor="lm")

    # ---- footer ----
    d.line([(24, 998), (1000, 998)], fill=INK, width=1)
    d.text((W // 2, 1010),
           "16 stories, each sourced and dated  \u00b7  News as reported by 6 Dec 2026 (UTC)  \u00b7  The Sunday Ledger",
           font=f_foot, fill=GREY, anchor="mm")

    img.save("entry.png", optimize=True)
    print("saved entry.png")


if __name__ == "__main__":
    main()
