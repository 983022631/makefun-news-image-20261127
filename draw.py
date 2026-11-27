"""Draw the 27 November 2026 world-news front page as entry.png.

Run once at build time:  python3 draw.py
The shipped program (main.py) only copies the finished entry.png, so the
grader needs no fonts and no Pillow. All wording below comes from wire
reports published on 26-27 November 2026 (Reuters, AP, Al Jazeera).
"""

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 243, 232)
INK = (20, 20, 20)
RED = (176, 42, 30)
BLUE = (29, 78, 137)
GREY = (84, 80, 72)
RULE = (120, 114, 100)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_width):
    lines, line = [], ""
    for word in text.split():
        trial = word if not line else line + " " + word
        if draw.textlength(trial, font=fnt) <= max_width:
            line = trial
        else:
            lines.append(line)
            line = word
    if line:
        lines.append(line)
    return lines


def draw_block(draw, x, y, width, kicker, headline, summary):
    """One news box; returns the y just below it."""
    draw.rectangle([x, y, x + 10, y + 19], fill=RED)
    draw.text((x + 20, y - 2), kicker, font=font(SANS_B, 21), fill=RED)
    y += 28
    for ln in wrap(draw, headline, font(SERIF_B, 28), width):
        draw.text((x, y), ln, font=font(SERIF_B, 28), fill=INK)
        y += 32
    y += 1
    for ln in wrap(draw, summary, font(SANS, 19), width):
        draw.text((x, y), ln, font=font(SANS, 19), fill=(45, 43, 40))
        y += 24
    return y


def globe(draw, cx, cy, r):
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=INK, width=3)
    draw.ellipse([cx - r // 2, cy - r, cx + r // 2, cy + r], outline=INK, width=2)
    draw.line([cx - r, cy, cx + r, cy], fill=INK, width=2)
    draw.line([cx - r, cy - r // 2, cx + r, cy - r // 2], fill=INK, width=1)
    draw.line([cx - r, cy + r // 2, cx + r, cy + r // 2], fill=INK, width=1)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    m = 38
    right = W - m

    # Masthead
    d.line([m, 34, right, 34], fill=INK, width=2)
    globe(d, m + 30, 88, 26)
    globe(d, right - 30, 88, 26)
    title = "THE WORLD TODAY"
    tf = font(SERIF_B, 58)
    tw = d.textlength(title, font=tf)
    d.text(((W - tw) / 2, 52), title, font=tf, fill=INK)
    date = "FRIDAY 27 NOVEMBER 2026"
    df = font(SANS_B, 30)
    dw = d.textlength(date, font=df)
    d.text(((W - dw) / 2, 126), date, font=df, fill=RED)
    sub = "The day's world news, in one page"
    sf = font(SERIF, 22)
    sw = d.textlength(sub, font=sf)
    d.text(((W - sw) / 2, 164), sub, font=sf, fill=GREY)
    d.line([m, 202, right, 202], fill=INK, width=4)
    d.line([m, 210, right, 210], fill=INK, width=1)

    # Lead story
    y = 228
    d.rectangle([m, y, m + 10, y + 24], fill=RED)
    d.text((m + 20, y - 2), "UKRAINE WAR", font=font(SANS_B, 24), fill=RED)
    y += 34
    for ln in wrap(d, "Kyiv braces for new mass strike", font(SERIF_B, 48), right - m):
        d.text((m, y), ln, font=font(SERIF_B, 48), fill=INK)
        y += 55
    y += 2
    lead = ("President Zelenskyy says Russia is preparing another mass strike "
            "in the coming days. President Trump says he pressed President "
            "Putin in China to pull back military aggression across Europe.")
    for ln in wrap(d, lead, font(SANS, 21), right - m):
        d.text((m, y), ln, font=font(SANS, 21), fill=(45, 43, 40))
        y += 27
    y += 6
    d.line([m, y, right, y], fill=RULE, width=1)
    y += 10

    # Two-column grid
    col_w = (right - m - 28) // 2
    x2 = m + col_w + 28
    y_left = draw_block(
        d, m, y, col_w, "STRAIT OF HORMUZ",
        "Tankers burn after mine strikes, Iran says",
        "Iran's Revolutionary Guards say two oil tankers hit naval mines "
        "and caught fire north of Oman's Khasab port. One carried over "
        "2 million barrels of crude.")
    y_right = draw_block(
        d, x2, y, col_w, "UNITED STATES",
        "Thanksgiving storm cuts power and flights",
        "70 mph gusts and flooding left hundreds of thousands without "
        "power. Over 400 flights were cancelled; the Macy's parade "
        "was postponed.")
    y = max(y_left, y_right) + 6
    d.line([m, y, right, y], fill=RULE, width=1)
    y += 10
    y_left = draw_block(
        d, m, y, col_w, "NORTH KOREA",
        "Kim orders wider tactical nuclear push",
        "Kim Jong Un inspected nuclear facilities and called for wider "
        "deployment of tactical nuclear weapons, state media reported.")
    y_right = draw_block(
        d, x2, y, col_w, "INDONESIA",
        "Rescuers hunt trapped gold miners",
        "Rescuers are searching a flooded illegal gold mine in West Java. "
        "At least 13 miners have died; others remain trapped 100 metres "
        "underground.")
    y = max(y_left, y_right) + 6
    d.line([m, y, right, y], fill=RULE, width=1)
    y += 10

    # Full-width closing story
    y = draw_block(
        d, m, y, right - m, "EUROPEAN UNION",
        "EU leaders clash over 1.6 trillion euro budget",
        "Leaders argued in Brussels over the 2028-2034 budget and Ukraine "
        "financing, aiming for a December deal. All 27 member states "
        "must agree.")
    assert y < 950, f"content overflows footer: y={y}"  # keep clear of footer rule

    # Footer
    d.line([m, 962, right, 962], fill=INK, width=2)
    foot = "Based on Reuters, AP and Al Jazeera reports of 26-27 November 2026"
    ff = font(SANS, 18)
    fw = d.textlength(foot, font=ff)
    d.text(((W - fw) / 2, 974), foot, font=ff, fill=GREY)

    img.save("entry.png", format="PNG")
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
