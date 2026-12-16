"""Generate a crisp looping brown-hand 'Open Notebook & Write 1-2-3' GIF (no static fake words for kids to copy!)."""

from pathlib import Path
from PIL import Image, ImageDraw

OUT_GIF = Path(__file__).resolve().parent / "assets" / "notebook_write.gif"


def draw_frame(step: int) -> Image.Image:
    W, H = 260, 195
    im = Image.new("RGB", (W, H), (254, 243, 199))
    d = ImageDraw.Draw(im)

    # Top pill banner
    d.rounded_rectangle([12, 8, W - 12, 34], radius=10, fill=(79, 70, 229))
    d.text((34, 15), "OPEN NOTEBOOK  -  WRITE!", fill=(255, 255, 255))

    # Open notebook cover (blue) + white lined pages
    d.rounded_rectangle([20, 42, 240, 184], radius=10, fill=(30, 64, 175), outline=(30, 27, 75), width=3)
    d.rounded_rectangle([28, 48, 128, 178], radius=5, fill=(255, 255, 255), outline=(148, 163, 184), width=2)
    d.rounded_rectangle([132, 48, 232, 178], radius=5, fill=(255, 255, 255), outline=(148, 163, 184), width=2)
    # Center spiral binding rings
    for ry in range(58, 174, 16):
        d.ellipse([123, ry, 137, ry + 8], fill=(71, 85, 105), outline=(30, 41, 59), width=1)
    # Blue ruled lines + pink margin on both pages
    for ly in range(68, 170, 20):
        d.line([(34, ly), (122, ly)], fill=(191, 219, 254), width=2)
        d.line([(138, ly), (226, ly)], fill=(191, 219, 254), width=2)
    d.line([(48, 50), (48, 176)], fill=(251, 113, 133), width=2)
    d.line([(152, 50), (152, 176)], fill=(251, 113, 133), width=2)

    # Left page static numbers 1-5 (already written!)
    for idx in range(5):
        y = 56 + idx * 20
        d.text((35, y), f"{idx+1}.", fill=(79, 70, 229))
        d.line([(54, y + 8), (112, y + 8)], fill=(148, 163, 184), width=3)

    # Right page progressive writing (3 lines animated across 12 frames: 0..11)
    row = min(2, step // 4)
    sub = step % 4  # 0..3 progress across the line
    for r in range(3):
        y = 66 + r * 28
        d.text((138, y), f"{r+1}.", fill=(5, 150, 105))
        if r < row:
            d.line([(158, y + 9), (218, y + 9)], fill=(30, 27, 75), width=4)
        elif r == row:
            end_x = 160 + sub * 18
            d.line([(158, y + 9), (end_x, y + 9)], fill=(30, 27, 75), width=4)

    # Pencil tip position tracks the active writing spot!
    px = 160 + sub * 18
    py = 66 + row * 28 + 9

    # Yellow pencil angled up-right from tip (px, py)
    d.polygon([(px, py), (px + 10, py - 14), (px + 16, py - 8)], fill=(254, 215, 170), outline=(120, 53, 15))
    d.ellipse([px - 2, py - 2, px + 3, py + 3], fill=(30, 41, 59))
    d.polygon([(px + 10, py - 14), (px + 52, py - 56), (px + 60, py - 48), (px + 16, py - 8)],
              fill=(250, 204, 21), outline=(161, 98, 7))
    d.polygon([(px + 52, py - 56), (px + 60, py - 64), (px + 68, py - 56), (px + 60, py - 48)],
              fill=(244, 114, 182), outline=(157, 23, 77))

    # Warm brown woman's hand gripping the pencil (palm + fingers + wrist + bright cuff)
    skin = (138, 84, 52)
    skin_dark = (96, 54, 30)
    # Palm & back of hand
    d.ellipse([px + 14, py - 18, px + 76, py + 30], fill=skin, outline=skin_dark, width=2)
    # Thumb & index finger wrapping around pencil shaft
    d.rounded_rectangle([px + 8, py - 16, px + 38, py - 2], radius=5, fill=skin, outline=skin_dark, width=2)
    d.rounded_rectangle([px + 14, py - 2, px + 44, py + 12], radius=5, fill=skin, outline=skin_dark, width=2)
    # Wrist & colourful sleeve cuff
    d.polygon([(px + 62, py + 4), (px + 110, py + 32), (px + 96, py + 58), (px + 50, py + 26)],
              fill=(219, 39, 119), outline=(131, 24, 67))

    return im


def main():
    frames = [draw_frame(i) for i in range(12)]
    frames[0].save(OUT_GIF, save_all=True, append_images=frames[1:], duration=170, loop=0, optimize=True)
    # Save one preview frame for visual verification
    frames[5].save(r"C:\Users\Utente\.gemini\antigravity\brain\af50cdef-6958-4303-87b9-42f578f75d6a\scratch\gif_preview.png")
    print(f"Created {OUT_GIF.name} ({OUT_GIF.stat().st_size:,} B, 12 frames)")


if __name__ == "__main__":
    main()
