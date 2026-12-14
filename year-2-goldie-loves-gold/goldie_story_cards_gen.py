"""Render 5 crisp rich-styled story card PNGs (gold pills + green mini-icon vocab pills) for PPTX & Backup PDF."""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

BASE_DIR = Path(__file__).resolve().parent
FC_DIR = BASE_DIR / "assets" / "flashcards"
OUT_DIR = BASE_DIR / "assets" / "cards"

FONT_BOLD = r"C:\Windows\Fonts\segoeuib.ttf"
FONT_REG = r"C:\Windows\Fonts\seguisb.ttf"

GOLD_FILL = (217, 119, 6)
GOLD_BORDER = (245, 158, 11)
GREEN_BG = (220, 252, 231)
GREEN_BD = (134, 239, 172)
GREEN_TXT = (22, 101, 52)
NAVY = (30, 41, 59)
WHITE = (255, 255, 255)


def _load_mini_icons():
    icons = {}
    for k in ["snowman", "star", "tree", "bell", "santa"]:
        im = Image.open(FC_DIR / f"{k}.jpg").convert("RGBA").resize((36, 36), Image.LANCZOS)
        icons[k] = im
    # Draw crisp mini present icon for "presents"
    g = Image.new("RGBA", (36, 36), (0, 0, 0, 0))
    d = ImageDraw.Draw(g)
    d.rounded_rectangle((4, 11, 32, 33), radius=4, fill=(220, 38, 38, 255), outline=(127, 29, 29, 255), width=2)
    d.rectangle((15, 11, 21, 33), fill=(250, 204, 21, 255))
    d.rectangle((4, 19, 32, 25), fill=(250, 204, 21, 255))
    d.ellipse((9, 3, 18, 12), outline=(250, 204, 21, 255), width=3)
    d.ellipse((18, 3, 27, 12), outline=(250, 204, 21, 255), width=3)
    icons["present"] = g
    return icons


# Each story is a list of paragraphs; each paragraph is a list of tokens:
# ("t", "plain text"), ("g", "gold"), or ("v", "icon_key", "vocab label")
STORIES = [
    [
        [("t", '"Hi! I\'m Goldie, and I love '), ("g", "GOLD"), ("t", "!")],
        [("t", "In the morning, I eat honey "), ("g", "gold"), ("t", " jam on toasted "), ("g", "gold"), ("t", " bread,")],
        [("t", "and I put a "), ("g", "gold"), ("t", ' bow right on my head!"')],
    ],
    [
        [("t", '"At school, we all drew a snowy white '), ("v", "snowman", "snowman"), ("t", " and I gave mine a "), ("g", "gold"), ("t", " hat with "), ("g", "gold"), ("t", " buttons too!")],
        [("t", "I like "), ("g", "gold"), ("t", ' so much there was nothing else I could do!"')],
    ],
    [
        [("t", '"Even at snack, I eat chocolate that looks like '), ("g", "gold"), ("t", " bars!")],
        [("t", "And I have a "), ("g", "gold"), ("t", " bag for all my school books - all filled with "), ("g", "gold"), ("t", " "), ("v", "star", "stars"), ("t", '!"')],
    ],
    [
        [("t", '"I\'m so happy, this year Mom and Dad covered our '), ("v", "tree", "Christmas tree"), ("t", " in "), ("g", "gold"), ("t", " jingle "), ("v", "bell", "bells"), ("t", ",")],
        [("t", "and all our "), ("v", "present", "presents"), ("t", " have "), ("g", "gold"), ("t", " ribbon and "), ("g", "gold"), ("t", ' wrapping as well!"')],
    ],
    [
        [("t", '"I like '), ("g", "gold"), ("t", ", but I really love "), ("v", "present", "presents"), ("t", " too!")],
        [("t", "I hope this year "), ("v", "santa", "Santa"), ("t", " brings me "), ("g", "gold"), ("t", " shoes with "), ("g", "gold"), ("t", " "), ("v", "bell", "bells"), ("t", " like the ones on the "), ("v", "tree", "Christmas tree"), ("t", ".")],
        [("t", "They'll match my "), ("g", "gold"), ("t", ' dress and be so cute and comfy!"')],
    ],
]


def _render_card(paragraphs, icons, out_path: Path):
    W, H = 980, 950
    im = Image.new("RGBA", (W, H), (255, 251, 235, 255))
    d = ImageDraw.Draw(im)
    f_reg = ImageFont.truetype(FONT_REG, 36)
    f_bold = ImageFont.truetype(FONT_BOLD, 36)
    f_btn = ImageFont.truetype(FONT_BOLD, 38)

    # White rounded story card + bottom golden Shout button
    d.rounded_rectangle((8, 8, W - 8, H - 120), radius=34, fill=WHITE, outline=(253, 224, 71), width=6)
    d.rounded_rectangle((8, H - 98, W - 8, H - 10), radius=26, fill=GOLD_FILL, outline=GOLD_BORDER, width=5)
    bt = "*   Shout:  GOLD!   *"
    bw = d.textlength(bt, font=f_btn)
    d.text(((W - bw) / 2, H - 78), bt, font=f_btn, fill=WHITE)

    pad_x, max_x = 46, W - 46
    y, line_h = 54, 62

    def _draw_tokens(tokens):
        nonlocal y
        x = pad_x
        # Expand plain text tokens into word-level pieces so wrapping works around pills!
        pieces = []
        for tok in tokens:
            if tok[0] == "t":
                for w in tok[1].split(" "):
                    if w:
                        pieces.append(("t", w + " "))
            else:
                pieces.append(tok)

        for tok in pieces:
            if tok[0] == "t":
                tw = d.textlength(tok[1], font=f_reg)
                if x + tw > max_x and x > pad_x:
                    x = pad_x; y += line_h
                d.text((x, y + 6), tok[1], font=f_reg, fill=NAVY)
                x += tw
            elif tok[0] == "g":
                tw = d.textlength(tok[1], font=f_bold)
                pw = tw + 28
                if x + pw > max_x and x > pad_x:
                    x = pad_x; y += line_h
                d.rounded_rectangle((x, y + 2, x + pw, y + 52), radius=14, fill=GOLD_FILL, outline=GOLD_BORDER, width=3)
                d.text((x + 14, y + 5), tok[1], font=f_bold, fill=WHITE)
                x += pw + 10
            elif tok[0] == "v":
                ico_k, lbl = tok[1], tok[2]
                tw = d.textlength(lbl, font=f_bold)
                pw = 36 + 10 + tw + 26
                if x + pw > max_x and x > pad_x:
                    x = pad_x; y += line_h
                d.rounded_rectangle((x, y + 2, x + pw, y + 52), radius=14, fill=GREEN_BG, outline=GREEN_BD, width=3)
                im.paste(icons[ico_k], (int(x + 10), int(y + 9)), icons[ico_k])
                d.text((x + 54, y + 5), lbl, font=f_bold, fill=GREEN_TXT)
                x += pw + 10
        y += line_h + 24

    for para in paragraphs:
        _draw_tokens(para)

    im.convert("RGB").save(out_path, quality=95)


def build_all_story_cards():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    icons = _load_mini_icons()
    for idx, story in enumerate(STORIES, 1):
        _render_card(story, icons, OUT_DIR / f"story_card_{idx}.png")
    print(f"Built 5 rich pill/icon story cards in {OUT_DIR}")


if __name__ == "__main__":
    build_all_story_cards()
