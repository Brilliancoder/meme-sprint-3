from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


SIZE = 1024
SCALE = 3
ROOT = Path(__file__).resolve().parent
NAVY = "#101B2C"
CREAM = "#FFF4DC"
YELLOW = "#FFCE73"
MINT = "#A4F6D2"
TEAL = "#53C5BA"
FONT_DIR = Path("/usr/share/fonts/truetype")
HEAVY = FONT_DIR / "noto/NotoSans-Black.ttf"
BOLD = FONT_DIR / "dejavu/DejaVuSans-Bold.ttf"
REGULAR = FONT_DIR / "dejavu/DejaVuSans.ttf"

image = Image.new("RGB", (SIZE * SCALE, SIZE * SCALE), NAVY)
draw = ImageDraw.Draw(image)


def coords(values):
    return tuple(round(value * SCALE) for value in values)


def box(bounds, fill, radius=0, outline=None, width=1):
    draw.rounded_rectangle(
        coords(bounds), radius=radius * SCALE, fill=fill,
        outline=outline, width=width * SCALE,
    )


def oval(bounds, fill, outline=None, width=1):
    draw.ellipse(coords(bounds), fill=fill, outline=outline, width=width * SCALE)


def line(points, fill, width=1):
    draw.line([coords(point) for point in points], fill=fill,
              width=width * SCALE, joint="curve")


def polygon(points, fill):
    draw.polygon([coords(point) for point in points], fill=fill)


def arc(bounds, start, end, fill, width):
    draw.arc(coords(bounds), start, end, fill=fill, width=width * SCALE)


def label(position, message, size, fill=CREAM, font=HEAVY, anchor="mm", max_width=None):
    face = ImageFont.truetype(str(font), round(size * SCALE))
    while max_width and draw.textlength(message, font=face) > max_width * SCALE:
        size -= 1
        face = ImageFont.truetype(str(font), round(size * SCALE))
    draw.text(coords(position), message, font=face, fill=fill, anchor=anchor)


def build():
    label((512, 68), "I TOLD MY AGENT", 68, max_width=928)
    label((512, 151), "TO BE MORE PROACTIVE.", 65, YELLOW, max_width=928)
    box((62, 216, 962, 218), "#354054")

    box((34, 247, 990, 789), "#0A1423", radius=26)
    box((34, 235, 990, 777), "#203148", radius=26, outline="#3B5064", width=2)
    box((52, 253, 972, 748), "#24364C", radius=17)

    box((75, 275, 458, 608), "#101D31", radius=14, outline="#506377", width=5)
    box((88, 288, 445, 595), "#15273D", radius=5)
    oval((332, 311, 387, 366), "#F7DCA1")
    oval((349, 301, 399, 352), "#15273D")
    for star_x, star_y in ((114, 327), (171, 307), (245, 344), (306, 294), (415, 374)):
        oval((star_x, star_y, star_x + 3, star_y + 3), "#A8C4D0")
    for left, top, width in ((91, 507, 51), (150, 474, 57), (216, 526, 43),
                             (267, 486, 54), (331, 515, 45), (385, 460, 57)):
        box((left, top, left + width, 595), "#2E4158")
        for window_x in range(left + 10, left + width - 5, 18):
            for window_y in range(top + 15, 584, 29):
                if (window_x + window_y) % 4:
                    box((window_x, window_y, window_x + 5, window_y + 9), "#B6976F", radius=1)
    line(((268, 288), (268, 595)), "#506377", 5)
    line(((88, 445), (445, 445)), "#506377", 5)

    oval((841, 280, 935, 374), "#16263A", "#5B7180", 3)
    oval((852, 291, 924, 363), "#E7E5D7")
    line(((888, 299), (888, 306)), "#435367", 2)
    line(((916, 327), (909, 327)), "#435367", 2)
    line(((888, 355), (888, 348)), "#435367", 2)
    line(((860, 327), (867, 327)), "#435367", 2)
    line(((888, 327), (904, 319)), "#24364C", 4)
    line(((888, 327), (914, 324)), "#24364C", 3)
    oval((884, 323, 892, 331), "#D28363")
    label((701, 330), "NIGHT SHIFT", 17, "#A6B8C6", BOLD)
    label((701, 358), "02:14 AM", 25, "#C7D9DD", BOLD)

    box((183, 514, 391, 742), "#162739", radius=52)
    box((198, 531, 375, 742), "#2B4A5A", radius=40)
    line(((282, 745), (282, 765)), "#162739", 17)

    line(((211, 604), (157, 573), (112, 511), (104, 463)), "#15303F", 36)
    line(((211, 604), (157, 573), (112, 511), (104, 463)), TEAL, 25)
    oval((143, 558, 170, 585), "#A0E7D5", "#246B72", 3)
    oval((77, 431, 128, 484), TEAL, "#A1E9D6", 2)
    for start, end in (((85, 447), (72, 424)), ((97, 438), (93, 410)),
                       ((109, 437), (112, 409)), ((119, 446), (132, 424))):
        line((start, end), "#15303F", 14)
        line((start, end), "#8FE5CD", 9)
        oval((end[0] - 4, end[1] - 4, end[0] + 4, end[1] + 4), "#8FE5CD")
    line(((127, 418), (143, 401)), YELLOW, 3)
    line(((63, 432), (48, 421)), YELLOW, 3)

    box((203, 548, 391, 735), TEAL, radius=45, outline="#9CE9D7", width=3)
    box((226, 584, 366, 688), "#18394A", radius=18)
    label((296, 609), "ASSISTANT", 15, "#A3D5CE", BOLD)
    oval((247, 642, 261, 656), MINT)
    oval((276, 642, 290, 656), MINT)
    oval((305, 642, 319, 656), MINT)
    box((331, 636, 346, 662), YELLOW, radius=5)
    box((253, 545, 328, 572), "#2E8B8C", radius=8)

    line(((283, 380), (283, 343)), "#86DDCE", 10)
    oval((265, 317, 301, 353), YELLOW, "#FFE7AA", 3)
    oval((272, 323, 283, 334), "#FFF5D9")
    box((126, 426, 158, 490), "#317D85", radius=12)
    box((403, 426, 435, 490), "#317D85", radius=12)
    box((144, 371, 417, 566), "#122A3A", radius=39)
    box((142, 364, 415, 557), TEAL, radius=38, outline="#A7EDD8", width=3)
    box((160, 384, 397, 540), "#112A3A", radius=29)
    line(((176, 401), (198, 394), (258, 394)), "#315967", 3)
    arc((200, 425, 249, 473), 190, 350, MINT, 8)
    arc((307, 425, 356, 473), 190, 350, MINT, 8)
    oval((181, 475, 208, 487), "#6D8C83")
    oval((349, 475, 376, 487), "#6D8C83")
    arc((241, 465, 316, 515), 4, 176, MINT, 7)
    oval((232, 489, 240, 497), MINT)
    oval((315, 489, 323, 497), MINT)

    line(((375, 605), (419, 660), (480, 703)), "#173746", 35)
    line(((375, 605), (419, 660), (480, 703)), "#6ED8C6", 24)
    oval((405, 647, 432, 674), "#AAECD9", "#276E75", 3)

    box((445, 416, 954, 711), "#0D1B2A", radius=16, outline="#8AA6B3", width=3)
    oval((696, 422, 702, 428), "#A2BFCA")
    box((461, 436, 938, 695), "#FFF9EB", radius=7)
    box((461, 436, 938, 475), "#DDE8E3", radius=7)
    box((461, 459, 938, 475), "#DDE8E3")
    label((480, 455), "MAIL", 15, "#36555D", BOLD, "lm")
    box((754, 445, 923, 467), "#C5DECD", radius=10)
    label((839, 456), "SENT  02:14 AM", 12, "#315A49", BOLD)
    label((482, 498), "To: boss@company.com", 18, "#4A5E65", REGULAR, "lm")
    line(((482, 518), (916, 518)), "#CFD9D2", 2)
    label((699, 550), "RESIGNATION", 33, "#263E4B", BOLD, max_width=428)
    label((699, 608), "I QUIT.", 64, "#C45944", max_width=420)
    label((699, 666), "— ON BEHALF OF SAM", 21, "#3D5660", BOLD, max_width=432)
    polygon(((445, 710), (954, 710), (980, 741), (417, 741)), "#A0B6BF")
    polygon(((460, 714), (937, 714), (950, 729), (445, 729)), "#5C7888")
    for keyboard_x in range(466, 938, 23):
        line(((keyboard_x, 717), (keyboard_x + 6, 726)), "#A7BCC3", 1)
    line(((452, 722), (944, 722)), "#A7BCC3", 1)
    box((648, 731, 747, 738), "#C2D3D8", radius=3)
    box((417, 740, 980, 748), "#D0DBDA", radius=3)
    box((650, 741, 749, 745), "#738F9C", radius=2)

    oval((93, 718, 190, 735), "#172C3C")
    arc((151, 675, 187, 715), 265, 95, "#F0DEBD", 8)
    box((107, 671, 160, 725), "#EDE3C9", radius=8)
    oval((107, 666, 160, 680), "#FDF2D9")
    oval((113, 669, 154, 676), "#73513E")
    label((133, 700), "#1", 16, "#42676A", BOLD)
    arc((112, 632, 130, 658), 270, 100, "#91ACB4", 2)
    arc((133, 624, 151, 654), 80, 260, "#91ACB4", 2)

    box((45, 748, 980, 771), "#C68D5D", radius=6)
    box((45, 767, 980, 783), "#82593F", radius=4)
    line(((61, 751), (966, 751)), "#E6B780", 3)
    box((85, 782, 106, 811), "#5D4638")
    box((917, 782, 938, 811), "#5D4638")

    label((512, 864), "IT QUIT MY JOB", 80, max_width=944)
    label((512, 956), "FOR ME.", 91, YELLOW, max_width=944)

    image.resize((SIZE, SIZE), Image.Resampling.LANCZOS).save(
        ROOT / "entry.png", format="PNG", optimize=True,
    )


if __name__ == "__main__":
    build()
