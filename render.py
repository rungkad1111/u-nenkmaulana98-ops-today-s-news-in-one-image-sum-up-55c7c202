"""Render the Monday front page (1024x1024) for 7 December 2026.

Draws a newspaper front page from the audited news data in this file:
one lead story, five illustrated stories, an ALSO ON strip, a TODAY
agenda line, a DATE CHECK line and a sources footer. All facts were
verified against published reports (see study file); no outcome is
invented — the Eisenkot deadline is reported as a deadline, not a result.

Run locally:  python3 render.py   -> writes entry.png next to this file.
Requires Pillow (local render only). The submitted program is main.py,
which only copies the committed entry.png (stdlib only, no network).
"""

import math
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 28
INK = (18, 18, 18)
PAPER = (250, 246, 236)
RED = (158, 27, 27)
GREY = (90, 86, 78)
RULE = (120, 112, 98)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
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


def text_block(draw, x, y, text, fnt, max_w, leading, color=INK):
    for ln in wrap(draw, text, fnt, max_w):
        draw.text((x, y), ln, font=fnt, fill=color)
        y += leading
    return y


def kicker(draw, x, y, text, color=RED, size=15):
    f = font(SANS_B, size)
    draw.text((x, y), text, font=f, fill=color)
    return y + size + 6


# ---------------------------------------------------------------- illustrations
def draw_clock_scene(draw, x, y, w, h):
    """Midnight over the Knesset: dark sky, clock at 12, dome silhouette."""
    draw.rectangle([x, y, x + w, y + h], fill=(16, 32, 56))
    for sx, sy, r in [(x + 30, y + 26, 2), (x + 90, y + 14, 2), (x + 170, y + 30, 2),
                      (x + 250, y + 18, 2), (x + 300, y + 44, 2), (x + 55, y + 60, 2)]:
        draw.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(255, 255, 255))
    # crescent moon
    draw.ellipse([x + w - 62, y + 14, x + w - 26, y + 50], fill=(245, 230, 170))
    draw.ellipse([x + w - 52, y + 10, x + w - 18, y + 46], fill=(16, 32, 56))
    # clock, centred in the upper area
    cx, cy, r = x + w // 2, y + 82, 54
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(250, 246, 236),
                 outline=(200, 170, 90), width=4)
    for ang in range(0, 360, 30):
        a = math.radians(ang)
        x1 = cx + int(0.86 * r * math.sin(a)); y1 = cy - int(0.86 * r * math.cos(a))
        x2 = cx + int(0.97 * r * math.sin(a)); y2 = cy - int(0.97 * r * math.cos(a))
        draw.line([x1, y1, x2, y2], fill=INK, width=3)
    draw.line([cx, cy, cx, cy - 38], fill=INK, width=4)   # hands to 12
    draw.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=RED)
    # Knesset silhouette along the bottom, clear of the clock
    base = y + h - 20
    draw.rectangle([x, base, x + w, y + h], fill=(8, 18, 34))
    draw.rectangle([x + 40, base - 22, x + w - 40, base], fill=(8, 18, 34))
    draw.pieslice([cx - 46, base - 58, cx + 46, base - 12], 180, 360,
                  fill=(8, 18, 34))
    draw.rectangle([cx - 4, base - 68, cx + 4, base - 56], fill=(8, 18, 34))
    for wx in range(x + 52, x + w - 60, 30):
        if abs(wx + 5 - cx) < 52:
            continue
        draw.rectangle([wx, base - 12, wx + 9, base - 2], fill=(245, 230, 170))
    draw.text((x + 10, y + 8), "ILLUSTRATION", font=font(SANS_B, 11),
              fill=(200, 205, 215))


def draw_gaza_scene(draw, x, y, w, h):
    """City skyline at dawn with a smoke plume rising from one roof."""
    draw.rectangle([x, y, x + w, y + h], fill=(238, 214, 178))
    draw.rectangle([x, y + h - 10, x + w, y + h], fill=(120, 96, 70))
    heights = [26, 36, 22, 32, 28, 38, 24]
    bx = x + 4
    bw = (w - 8) // len(heights)
    for hh in heights:
        draw.rectangle([bx, y + h - 10 - hh, bx + bw - 3, y + h - 10],
                       fill=(88, 70, 52))
        bx += bw
    # smoke plume above the tallest building (6th)
    px = x + 4 + 5 * bw + bw // 2
    for cx, cy, r in [(px, y + 8, 9), (px + 6, y + 18, 11), (px - 2, y + 28, 8)]:
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(120, 116, 110))
    draw.ellipse([x + 10, y + 10, x + 30, y + 30], fill=(245, 200, 90))


def draw_hormuz_scene(draw, x, y, w, h):
    """Jet over the strait, drone boat below."""
    draw.rectangle([x, y, x + w, y + h], fill=(176, 208, 228))
    draw.rectangle([x, y + h - 26, x + w, y + h], fill=(28, 84, 128))
    draw.rectangle([x, y + h - 26, x + w, y + h - 21], fill=(120, 180, 210))
    # jet side profile, centred
    jx, jy = x + w // 2, y + 16
    draw.polygon([(jx - 58, jy + 6), (jx + 52, jy), (jx + 62, jy + 5),
                  (jx + 30, jy + 10), (jx - 20, jy + 12)], fill=(40, 44, 52))
    draw.polygon([(jx - 8, jy + 2), (jx + 8, jy - 14), (jx + 18, jy + 2)],
                 fill=(40, 44, 52))
    draw.polygon([(jx - 34, jy + 10), (jx - 20, jy + 22), (jx - 8, jy + 10)],
                 fill=(40, 44, 52))
    # drone boat with mast beacon
    bx, by = x + w // 2 - 36, y + h - 20
    draw.polygon([(bx, by), (bx + 72, by), (bx + 62, by + 12), (bx + 10, by + 12)],
                 fill=(226, 232, 236))
    draw.rectangle([bx + 32, by - 12, bx + 36, by], fill=(60, 64, 70))
    draw.ellipse([bx + 29, by - 18, bx + 39, by - 8], fill=(200, 60, 40))


def draw_scam_scene(draw, x, y, w, h):
    """Shield with 120."""
    draw.rectangle([x, y, x + w, y + h], fill=(24, 64, 96))
    cx = x + w // 2
    draw.polygon([(cx - 42, y + 6), (cx + 42, y + 6), (cx + 42, y + 30),
                  (cx, y + h - 6), (cx - 42, y + 30)], fill=(250, 246, 236))
    draw.polygon([(cx - 34, y + 13), (cx + 34, y + 13), (cx + 34, y + 30),
                  (cx, y + h - 13), (cx - 34, y + 30)], fill=(24, 64, 96))
    label = "120"
    f = font(SANS_B, 24)
    draw.text((cx - draw.textlength(label, font=f) / 2, y + 18), label,
              font=f, fill=(255, 255, 255))


def draw_ai_scene(draw, x, y, w, h):
    """Watching eye with circuit dots."""
    draw.rectangle([x, y, x + w, y + h], fill=(28, 28, 34))
    cx, cy = x + w // 2, y + h // 2
    draw.ellipse([cx - 52, cy - 22, cx + 52, cy + 22], fill=(250, 246, 236))
    draw.ellipse([cx - 20, cy - 20, cx + 20, cy + 20], fill=(158, 27, 27))
    draw.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=(18, 18, 18))
    for dx, dy in [(-64, -16), (64, -16), (-64, 16), (64, 16)]:
        draw.ellipse([cx + dx - 3, cy + dy - 3, cx + dx + 3, cy + dy + 3],
                     fill=(90, 180, 220))


def draw_lula_scene(draw, x, y, w, h):
    """Hospital cross over green-yellow (Brazil) bands."""
    draw.rectangle([x, y, x + w, y + h], fill=(250, 246, 236))
    draw.rectangle([x, y, x + w, y + 7], fill=(0, 140, 70))
    draw.rectangle([x, y + h - 7, x + w, y + h], fill=(240, 200, 40))
    cx, cy = x + w // 2, y + h // 2
    draw.ellipse([cx - 30, cy - 30, cx + 30, cy + 30], fill=(0, 140, 70))
    draw.rectangle([cx - 7, cy - 20, cx + 7, cy + 20], fill=(255, 255, 255))
    draw.rectangle([cx - 20, cy - 7, cx + 20, cy + 7], fill=(255, 255, 255))


# ---------------------------------------------------------------- page
def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    x0, x1 = MARGIN, W - MARGIN

    # ---- masthead
    y = 10
    d.text((x0, y), "THE MONDAY PAGE", font=font(SERIF_B, 54), fill=INK)
    d.text((x1 - d.textlength("No. 341", font=font(SANS_B, 14)),
            y + 32), "No. 341", font=font(SANS_B, 14), fill=GREY)
    y = 78
    d.line([x0, y, x1, y], fill=INK, width=3)
    y += 7
    d.text((x0, y), "MONDAY 7 DECEMBER 2026  ·  EARLY EDITION  ·  ALL TIMES UTC",
           font=font(SANS_B, 15), fill=INK)
    y += 22
    d.line([x0, y, x1, y], fill=INK, width=1)
    y += 5
    d.text((x0, y),
           "Early edition — Monday's stories, each with its source; "
           "Eisenkot's deadline falls tonight.",
           font=font(SANS, 12), fill=GREY)
    y += 17
    d.line([x0, y, x1, y], fill=INK, width=3)
    y += 9

    # ---- LEAD
    lead_top = y
    lead_w_text = 600
    ly = kicker(d, x0, lead_top, "ISRAEL  ·  THE MIDNIGHT TEST")
    ly = text_block(d, x0, ly, "Eisenkot's midnight test to end the Netanyahu era",
                    font(SERIF_B, 38), lead_w_text, 43)
    ly += 6
    ly = text_block(d, x0, ly,
                    "Opposition leader Gadi Eisenkot has until midnight tonight to tell "
                    "President Herzog he can form a government — or ask for a 14-day "
                    "extension. At midday Sunday he was still short of the 61 seats "
                    "needed in the 120-seat Knesset. If he fails, the mandate can pass "
                    "to another lawmaker.",
                    font(SANS, 17), lead_w_text, 22)
    ly += 6
    d.text((x0, ly), "AP · Reuters · CNN — 7 Dec 2026",
           font=font(SANS_B, 13), fill=GREY)
    lead_h = ly + 18 - lead_top
    draw_clock_scene(d, x0 + lead_w_text + 16, lead_top,
                     x1 - x0 - lead_w_text - 16, lead_h)
    y = lead_top + lead_h + 6
    d.line([x0, y, x1, y], fill=INK, width=2)
    y += 7

    # ---- ROW 2: Gaza + Hormuz
    row2_top = y
    col_w = (x1 - x0 - 24) // 2
    stories2 = [
        ("GAZA  ·  MIDDLE EAST", "Israeli strike kills Hamas military chief",
         "Nafiz Subaih, 52, died in a pre-dawn strike on a Gaza City apartment; "
         "Hamas confirmed his death. Six were killed, including two children, "
         "and 12 wounded — the fifth Hamas military chief killed since "
         "October 2023.",
         "Reuters · NPR — 7 Dec 2026", draw_gaza_scene),
        ("THE GULF  ·  STRAIT OF HORMUZ", "US probes friendly fire in F-16 loss",
         "A US F-16 went down on Friday near the Strait of Hormuz; its pilot was "
         "rescued by a Saronic Corsair drone boat. Washington is investigating "
         "whether friendly fire brought it down; Iran claims it seized the "
         "rescue boat.",
         "The Wall Street Journal — 7 Dec 2026", draw_hormuz_scene),
    ]
    row2_bottom = row2_top
    for i, (kick, head, body, src, scene) in enumerate(stories2):
        cx = x0 + i * (col_w + 24)
        cy = kicker(d, cx, row2_top, kick, size=14)
        cy = text_block(d, cx, cy, head, font(SERIF_B, 26), col_w, 30)
        cy += 4
        cy = text_block(d, cx, cy, body, font(SANS, 16), col_w, 20)
        cy += 5
        d.text((cx, cy), src, font=font(SANS_B, 12), fill=GREY)
        cy += 20
        scene(d, cx, cy, col_w, 48)
        row2_bottom = max(row2_bottom, cy + 48)
    y = row2_bottom + 6
    d.line([x0, y, x1, y], fill=INK, width=2)
    y += 7

    # ---- ROW 3: Sri Lanka + MI6 + Lula
    row3_top = y
    col3 = (x1 - x0 - 48) // 3
    stories3 = [
        ("ASIA  ·  CYBERCRIME", "Sri Lanka arrests 120 in scam raid",
         "Police raided a scam centre in Colombo on a Chinese tip-off. The 120 "
         "held — 79 Vietnamese, 39 Chinese, 2 Cambodian — are remanded until "
         "16 Dec.",
         "AFP — 7 Dec 2026", draw_scam_scene),
        ("LONDON  ·  INTELLIGENCE", "MI6 chief warns of AI peril",
         "Blaise Metreweli warned the Doha Forum of AI's “potentially "
         "catastrophic risks”. Russian casualties: 1.6m since 2022.",
         "Reuters · The Times — 7 Dec 2026", draw_ai_scene),
        ("BRAZIL  ·  LATIN AMERICA", "Lula back at work on Monday",
         "Brazil's president, 81, had a cancerous skin lesion removed from his "
         "arm on Saturday. He resumes duties today.",
         "AFP — 7 Dec 2026", draw_lula_scene),
    ]
    row3_bottom = row3_top
    for i, (kick, head, body, src, scene) in enumerate(stories3):
        cx = x0 + i * (col3 + 24)
        scene(d, cx, row3_top, col3, 40)
        cy = kicker(d, cx, row3_top + 46, kick, size=13)
        cy = text_block(d, cx, cy, head, font(SERIF_B, 21), col3, 25)
        cy += 3
        cy = text_block(d, cx, cy, body, font(SANS, 13), col3, 17)
        cy += 5
        d.text((cx, cy), src, font=font(SANS_B, 12), fill=GREY)
        row3_bottom = max(row3_bottom, cy + 15)
    y = row3_bottom + 6
    d.line([x0, y, x1, y], fill=INK, width=2)
    y += 7

    # ---- ALSO ON
    y = text_block(d, x0, y, "ALSO ON MONDAY", font(SANS_B, 15), x1 - x0, 19,
                   color=RED)
    y += 2
    also = [
        "US audits H-1B and PERM visa programmes",
        "Bondi arrest before shooting anniversary",
        "China's “brazen” space weapon test",
        "54 killed in village attacks, Nigeria",
        "Fujian tunnel fire kills more than 20",
        "Trump invites Tinubu, Ruto to G20",
    ]
    col_a = (x1 - x0 - 40) // 3
    ay = y
    for i, item in enumerate(also):
        cx = x0 + (i % 3) * (col_a + 20)
        cy = ay + (i // 3) * 19
        d.text((cx, cy), "▪ ", font=font(SANS_B, 13), fill=RED)
        f_item = font(SANS, 13)
        assert d.textlength(item, font=f_item) <= col_a - 14, \
            f"ALSO ON item wraps: {item!r}"
        d.text((cx + 14, cy), item, font=f_item, fill=INK)
    y = ay + 42
    d.line([x0, y, x1, y], fill=RULE, width=1)
    y += 7

    # ---- TODAY agenda + DATE CHECK + footer
    y = text_block(d, x0, y,
                   "TODAY:  Eurozone Q3 GDP  ·  FA Cup draw 18:30 UK  ·  "
                   "Pearl Harbor 85th  ·  Civil Aviation Day  ·  GITEX opens  ·  "
                   "Supreme Court hearing",
                   font(SANS_B, 13), x1 - x0, 16)
    y += 2
    y = text_block(d, x0, y,
                   "DATE CHECK — NOT TODAY:  F1 Abu Dhabi GP — 6 Dec  ·  N. London "
                   "derby — 6 Dec  ·  Buffett & Caine — 3 Dec  ·  US jobs report — "
                   "4 Dec  ·  RBI rate rise — 4 Dec",
                   font(SANS_B, 13), x1 - x0, 16, color=RED)
    y += 2
    d.line([x0, y, x1, y], fill=RULE, width=1)
    y += 5
    text_block(d, x0, y,
               "Sources: AP · Reuters · CNN · WSJ · AFP · The Times · SCMP · The "
               "Daily Jagran. Every story verified against published reports. "
               "Illustrations drawn in code.",
               font(SANS, 11), x1 - x0, 15, color=GREY)
    assert y <= H, f"layout overflow: footer ends at {y}"
    print("footer ends y =", y)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes; footer ends y =", y)


if __name__ == "__main__":
    render()
