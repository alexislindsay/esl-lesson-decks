"""Deduplicated base64 asset loader for 100% offline USB Smartboard HTML5 presenter."""

import base64
from pathlib import Path


def _b64_uri(path: Path, mime: str) -> str:
    return f"data:{mime};base64,{base64.b64encode(path.read_bytes()).decode('ascii')}"


def load_image_map(assets_dir: Path) -> dict:
    """Return {key: data_uri} once per image so zero base64 data is duplicated."""
    tiles = assets_dir / "tiles"
    imgs = {
        "p16": _b64_uri(assets_dir / "page16_top_photos.png", "image/png"),
        "p17": _b64_uri(assets_dir / "page17_dice_grid.png", "image/png"),
        "act7": _b64_uri(assets_dir / "page17_act7_bubbles.png", "image/png"),
        "draw_gif": _b64_uri(assets_dir / "drawing_demo.gif", "image/gif"),
        "clown": _b64_uri(tiles / "p16_clown.png", "image/png"),
        "pirate": _b64_uri(tiles / "p16_pirate.png", "image/png"),
        "hockey": _b64_uri(tiles / "p16_hockey.png", "image/png"),
        "baseball": _b64_uri(tiles / "p16_baseball.png", "image/png"),
        "socks": _b64_uri(tiles / "socks_icon.png", "image/png"),
    }
    for r in range(1, 5):
        for c in range(1, 7):
            k = f"r{r}c{c}"
            imgs[k] = _b64_uri(tiles / f"{k}.png", "image/png")
    return imgs
