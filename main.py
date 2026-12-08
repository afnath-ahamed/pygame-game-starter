from contextlib import nullcontext
from dataclasses import dataclass
from pathlib import Path
import tomllib

import pygame


PROJECT_ROOT = Path(__file__).resolve().parent


@dataclass(frozen=True)
class Settings:
    title: str
    size: tuple[int, int]
    background: Path


def load_settings(path: Path = PROJECT_ROOT / "settings.toml") -> Settings:
    with path.open("rb") as file:
        game = tomllib.load(file)["game"]
    return Settings(game["title"], (game["width"], game["height"]),
                    path.parent / game["background"])


def background_crop(source_rect: pygame.Rect, size: tuple[int, int]) -> pygame.Rect:
    width, height = size
    crop = source_rect.copy()
    center = crop.center
    if crop.width * height > crop.height * width:
        crop.width = max(1, round(crop.height * width / height))
    else:
        crop.height = max(1, round(crop.width * height / width))
    crop.center = center
    return crop


def fit_background(image: pygame.Surface, size: tuple[int, int]) -> pygame.Surface:
    """Fill the window by cropping the center of the image before scaling."""
    crop = background_crop(image.get_rect(), size)
    return pygame.transform.smoothscale(image.subsurface(crop), size)


def run_window(image: pygame.Surface) -> None:
    clock = pygame.time.Clock()
    background = None

    while True:
        events = {event.type for event in pygame.event.get()}
        if pygame.QUIT in events:
            break

        screen = pygame.display.get_surface()
        size = screen.get_size()
        if all(size):
            resized = background is None or background.get_size() != size
            if resized:
                background = fit_background(image, size)
            if resized or events & {pygame.WINDOWEXPOSED, pygame.WINDOWRESTORED}:
                screen.blit(background, (0, 0))
                pygame.display.flip()
        clock.tick(60)


def main() -> None:
    settings = load_settings()
    pygame.display.init()
    try:
        pygame.display.set_mode(settings.size, pygame.RESIZABLE)
        pygame.display.set_caption(settings.title)
        image = pygame.image.load(str(settings.background)).convert()

        live_resize = nullcontext()
        if pygame.display.get_driver() == "windows":
            from windows_resize import repaint_during_resize

            hwnd = pygame.display.get_wm_info()["window"]
            live_resize = repaint_during_resize(hwnd, image, background_crop)
        with live_resize:
            run_window(image)
    finally:
        pygame.quit()


if __name__ == "__main__":
    main()
