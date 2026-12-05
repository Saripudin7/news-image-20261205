#!/usr/bin/env python3
"""Render the 5 December 2026 world-news infographic (1024x1024 PNG).

Draws the image from the six verified stories below, using only Pillow
(available on this build machine). The submitted entrypoint main.py does
NOT use this file: it only copies the rendered entry.png.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 236)
INK = (20, 32, 46)
NAVY = (14, 42, 71)
NAVY2 = (18, 54, 92)
RED = (180, 35, 24)
GOLD = (232, 181, 77)
GREY = (90, 98, 110)
CARD = (255, 255, 255)
LINE = (205, 198, 186)

F_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
F_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap, returns list of lines that fit max_w pixels."""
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


def draw_card(draw, x, y, w, h, kicker, headline, summary, source,
              head_size=23, sum_size=17):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=10,
                           fill=CARD, outline=LINE, width=2)
    pad = 20
    cx = x + pad
    cy = y + 16
    fk = font(F_BOLD, 14)
    draw.text((cx, cy), kicker, font=fk, fill=RED)
    cy += 24
    fh = font(F_BOLD, head_size)
    for line in wrap(draw, headline, fh, w - 2 * pad):
        draw.text((cx, cy), line, font=fh, fill=INK)
        cy += head_size + 4
    cy += 4
    fs = font(F_REG, sum_size)
    sum_lines = wrap(draw, summary, fs, w - 2 * pad)[:3]
    for line in sum_lines:
        draw.text((cx, cy), line, font=fs, fill=(52, 62, 76))
        cy += sum_size + 5
    fs2 = font(F_REG, 13)
    draw.text((cx, y + h - 26), "Source: " + source, font=fs2, fill=GREY)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- Masthead ----
    d.rectangle([0, 0, W, 116], fill=NAVY)
    d.rectangle([0, 116, W, 122], fill=GOLD)
    # small globe glyph, right side
    gx, gy, gr = 946, 58, 34
    d.ellipse([gx - gr, gy - gr, gx + gr, gy + gr], outline=GOLD, width=3)
    d.ellipse([gx - 14, gy - gr, gx + 14, gy + gr], outline=GOLD, width=2)
    d.line([gx - gr, gy, gx + gr, gy], fill=GOLD, width=2)
    d.arc([gx - gr, gy - 16, gx + gr, gy + 16], 0, 180, fill=GOLD, width=2)
    d.text((28, 16), "THE WORLD IN ONE DAY", font=font(F_BOLD, 56),
           fill=(255, 255, 255))
    d.text((30, 80), "SATURDAY  •  5 DECEMBER 2026",
           font=font(F_BOLD, 25), fill=GOLD)

    # ---- Lead story ----
    x, y, w, h = 24, 138, 976, 196
    d.rounded_rectangle([x, y, x + w, y + h], radius=10,
                        fill=NAVY2, outline=NAVY, width=2)
    pad = 22
    cx = x + pad
    cy = y + 15
    d.text((cx, cy), "LEAD  •  MIDDLE EAST — WAR WITH IRAN",
           font=font(F_BOLD, 15), fill=GOLD)
    cy += 28
    fh = font(F_BOLD, 32)
    for line in wrap(d, "U.S. F-16 goes down near Strait of Hormuz — pilot rescued by drone boat",
                     fh, w - 2 * pad):
        d.text((cx, cy), line, font=fh, fill=(255, 255, 255))
        cy += 36
    cy += 3
    fs = font(F_REG, 18)
    lead_sum = ("The jet went down on a mission near the vital waterway; early signs "
                "point to a possible shootdown. An uncrewed drone boat pulled the pilot "
                "from the sea — President Trump says he is in \u201cgreat shape\u201d.")
    for line in wrap(d, lead_sum, fs, w - 2 * pad):
        d.text((cx, cy), line, font=fs, fill=(214, 224, 236))
        cy += 23
    d.text((cx, y + h - 24), "Sources: Wall Street Journal · Reuters · CNN",
           font=font(F_REG, 13), fill=(170, 186, 205))

    # ---- Four stories, 2 x 2 grid ----
    gy0, gh, gap = 350, 190, 14
    cw = (976 - gap) // 2
    draw_card(d, 24, gy0, cw, gh,
              "PAKISTAN  •  SECURITY",
              "Militants seize hostages at Barrick\u2019s Reko Diq mine",
              "Gunmen stormed a camp at the huge copper-gold project in Balochistan "
              "and took several people hostage, including foreign nationals.",
              "Reuters · CNN")
    draw_card(d, 24 + cw + gap, gy0, cw, gh,
              "UNITED STATES  •  ECONOMY",
              "U.S. jobs shock: 6,000 jobs lost in November",
              "The economy unexpectedly shed 6,000 jobs, against forecasts of a "
              "90,000 gain, in the November report.",
              "CBS News · Bureau of Labor Statistics")
    draw_card(d, 24, gy0 + gh + gap, cw, gh,
              "MARKETS  •  CRYPTO",
              "Bitcoin slides below $50,000",
              "The largest cryptocurrency fell under $50,000 as worries over "
              "encryption security and tech stocks spread.",
              "Wall Street Journal · Decrypt")
    draw_card(d, 24 + cw + gap, gy0 + gh + gap, cw, gh,
              "INDIA  •  ECONOMY",
              "India\u2019s central bank lifts repo rate to 6%",
              "The Reserve Bank of India raised its policy rate by 50 basis points "
              "to 6% in a bid to tame inflation.",
              "Reserve Bank of India")

    # ---- Sixth story, full width ----
    y6, h6 = 758, 112
    d.rounded_rectangle([24, y6, 1000, y6 + h6], radius=10,
                        fill=CARD, outline=LINE, width=2)
    cx = 44
    cy = y6 + 14
    d.text((cx, cy), "EAST ASIA  •  DIPLOMACY",
           font=font(F_BOLD, 14), fill=RED)
    cy += 25
    d.text((cx, cy), "Kim Jong Un returns home after state visit to China",
           font=font(F_BOLD, 25), fill=INK)
    cy += 33
    d.text((cx, cy),
           "North Korea\u2019s leader ended his official visit to Beijing after talks "
           "with President Xi Jinping.",
           font=font(F_REG, 17), fill=(52, 62, 76))
    d.text((1000 - 44 - d.textlength("Source: KCNA", font=font(F_REG, 13)),
            y6 + h6 - 26), "Source: KCNA", font=font(F_REG, 13), fill=GREY)

    # ---- Ticker ----
    ty, th = 884, 80
    d.rounded_rectangle([24, ty, 1000, ty + th], radius=10, fill=NAVY)
    d.text((44, ty + 11), "ALSO TODAY", font=font(F_BOLD, 16), fill=GOLD)
    ft = font(F_REG, 17)
    tick1 = "Gukesh draws Game 9 of the World Chess Championship  •  Papua unrest death toll rises to 62"
    tick2 = "King Charles III and tech leaders unveil AI-risk principles  •  Tesla driver-assist launches in China"
    d.text((44, ty + 35), tick1, font=ft, fill=(255, 255, 255))
    d.text((44, ty + 58), tick2, font=ft, fill=(255, 255, 255))

    # ---- Footer ----
    d.text((W // 2, 974),
           "All six stories happened, or were first reported, on 5 December 2026.",
           font=font(F_REG, 15), fill=GREY, anchor="ma")
    d.text((W // 2, 995),
           "Image drawn for the make.fun news-image-20261205 bounty.",
           font=font(F_REG, 14), fill=GREY, anchor="ma")

    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
