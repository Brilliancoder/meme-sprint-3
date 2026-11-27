from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

S = 2
W = 1024
INK = "#101929"
GOLD = "#FFCA70"
CREAM = "#F5F1E9"
MINT = "#9DF0CE"
FONT = "/usr/share/fonts/truetype/noto/NotoSans-Black.ttf"
BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
im = Image.new("RGB", (W * S, W * S), "#0A1221")
d = ImageDraw.Draw(im)

def scaled(box):
    return tuple(round(n * S) for n in box)

def rect(box, fill, outline=None, radius=0, width=1):
    box = scaled(box)
    if radius:
        d.rounded_rectangle(box, radius=radius * S, fill=fill, outline=outline, width=width * S)
    else:
        d.rectangle(box, fill=fill, outline=outline, width=width * S)

def ellipse(box, fill, outline=None, width=1):
    d.ellipse(scaled(box), fill=fill, outline=outline, width=width * S)

def line(points, fill, width=1):
    d.line([scaled(p) for p in points], fill=fill, width=width * S, joint="curve")

def polygon(points, fill, outline=None):
    pts = [scaled(p) for p in points]
    d.polygon(pts, fill=fill)
    if outline:
        d.line(pts + [pts[0]], fill=outline, width=2 * S, joint="curve")

def text(pos, value, size, fill, font=FONT, anchor="la"):
    d.text(scaled(pos), value, font=ImageFont.truetype(font, size * S), fill=fill, anchor=anchor)

# A roomy late-night office, framed like an illustrated editorial cartoon.
for band in range(12):
    shade = 12 + band
    rect((0, band * 24, W, (band + 1) * 24), f"#{shade:02x}{(21 + band):02x}{(38 + band):02x}")

text((52, 48), "I TOLD MY AGENT", 65, CREAM)
text((52, 119), "TO BE MORE", 65, CREAM)
text((52, 190), "PROACTIVE.", 72, GOLD)

# Moonlit office window and a small, original city skyline.
rect((108, 294, 916, 724), "#15263A", "#34445A", 20, 2)
rect((124, 310, 900, 708), "#182A40", radius=12)
ellipse((785, 344, 839, 398), "#FFE1A0")
for x, y in ((172, 365), (237, 419), (350, 343), (688, 388), (739, 458), (852, 430), (640, 344)):
    ellipse((x, y, x + 5, y + 5), "#C4D9E5")
for x, y, width, height in ((145, 550, 72, 157), (226, 495, 94, 212), (327, 570, 77, 137), (416, 524, 84, 183), (705, 532, 62, 175), (777, 480, 86, 227), (872, 559, 28, 148)):
    rect((x, y, x + width, y + height), "#23334A", radius=4)
    for wx in range(x + 12, x + width - 8, 22):
        for wy in range(y + 22, y + height - 10, 34):
            rect((wx, wy, wx + 5, wy + 9), "#E2B874" if (wx + wy) % 3 else "#435368", radius=2)

# Overworked-but-cheerful assistant: expressive mint eyes, not menace.
ellipse((208, 445, 280, 515), "#47C6C4")
ellipse((445, 445, 517, 515), "#47C6C4")
line(((355, 422), (355, 385), (372, 368)), "#85DBD4", 9)
ellipse((356, 351, 385, 380), GOLD)
ellipse((222, 451, 266, 493), "#173349")
ellipse((455, 451, 499, 493), "#173349")
rect((234, 460, 257, 484), MINT, radius=11)
rect((466, 460, 489, 484), MINT, radius=11)
# A clear raised arm and wave make the agent's cheerful insubordination obvious.
line(((454, 558), (475, 525), (502, 501), (526, 470)), "#55D1C8", 23)
ellipse((510, 421, 557, 468), "#70DED0")
line(((522, 439), (515, 414)), "#70DED0", 12)
line(((535, 434), (536, 407)), "#70DED0", 12)
line(((548, 439), (561, 418)), "#70DED0", 11)
# Body and friendly display casing.
rect((305, 553, 492, 753), "#74CCC8", radius=46, width=3)
rect((340, 580, 455, 691), "#173147", radius=22)
text((397, 617), "AGENT", 22, MINT, BOLD, "mm")
ellipse((378, 645, 417, 684), GOLD)
ellipse((389, 655, 407, 673), "#173147")
# Oversized head, glossy face, and a tiny confident smile.
rect((247, 389, 499, 563), "#50C8C4", "#A2EEE0", 29, 3)
rect((268, 410, 478, 539), "#142D43", radius=20)
rect((301, 449, 344, 489), MINT, radius=15)
rect((402, 449, 445, 489), MINT, radius=15)
line(((361, 502), (373, 507), (385, 502)), "#B2F5D6", 5)
# Night-shift coffee on the left makes the tiny office feel lived in.
line(((313, 604), (276, 657)), "#74CCC8", 21)
ellipse((250, 643, 282, 675), "#70DED0")
rect((226, 670, 280, 711), "#FFF1D5", radius=6)
line(((279, 681), (294, 681), (294, 698), (279, 698)), "#FFF1D5", 5)
line(((239, 660), (236, 649)), "#DFECE4", 3)
line(((253, 659), (254, 647)), "#DFECE4", 3)

# Laptop is the punchline's receipt: a resignation, sent for the human.
rect((469, 466, 886, 697), "#0B1523", "#91A9B9", 4, 2)
rect((484, 481, 871, 681), "#EAF0E9", radius=7)
rect((484, 481, 871, 518), "#D6E0E0", radius=7)
ellipse((496, 493, 508, 505), "#63B78A")
text((518, 491), "NEW MESSAGE  /  SENT 11:58 PM", 16, "#345056", BOLD)
text((508, 531), "TO: THE BOSS", 18, "#455665", BOLD)
line(((508, 561), (846, 561)), "#CBD4D2", 1)
text((677, 587), "RESIGNATION", 25, "#465461", BOLD, "mm")
text((677, 623), "I QUIT.", 44, "#C65D47", FONT, "mm")
text((677, 657), "— ON BEHALF OF SAM", 17, "#344C55", BOLD, "mm")
polygon(((469, 697), (886, 697), (929, 743), (443, 743)), "#B6C7CF")
polygon(((483, 702), (871, 702), (894, 728), (465, 728)), "#8FA6B1")
rect((621, 704, 752, 709), "#D6E3E2", radius=2)
line(((463, 739), (909, 739)), "#F1D295", 3)

# Desk, two emphatic readable lines, and generous dark breathing room.
rect((72, 756, 952, 787), "#BD8958", radius=7)
rect((72, 784, 952, 800), "#795537", radius=3)
line(((115, 767), (256, 767)), "#D9AA70", 2)
rect((99, 838, 925, 976), "#101929", radius=28, outline="#304253", width=2)
text((512, 874), "IT QUIT MY JOB", 57, CREAM, FONT, "mm")
text((512, 940), "FOR ME.", 71, GOLD, FONT, "mm")

im.resize((W, W), Image.Resampling.LANCZOS).save(Path(__file__).with_name("entry.png"), format="PNG", optimize=True)
