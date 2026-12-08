import os
import unittest
from unittest.mock import patch

import pygame

from main import fit_background, load_settings, main


class StarterTests(unittest.TestCase):
    def test_background_fills_window_and_stays_in_proportion(self):
        source = pygame.Surface((600, 600))
        source.fill((20, 30, 40))
        pygame.draw.rect(source, "white", (250, 250, 100, 100))
        for size in ((1280, 720), (1200, 300), (300, 1200), (320, 180), (1, 1)):
            with self.subTest(size=size):
                frame = fit_background(source, size)
                self.assertEqual(frame.get_size(), size)
                self.assertGreater(min(pygame.image.tobytes(frame, "RGB")), 0)
                if size != (1, 1):
                    shapes = pygame.mask.from_threshold(
                        frame, (255, 255, 255, 255), (10, 10, 10, 255)
                    ).get_bounding_rects()
                    self.assertEqual(len(shapes), 1)
                    self.assertLessEqual(abs(shapes[0].width - shapes[0].height), 2)

    def test_normal_entry_point_renders_configured_background(self):
        settings = load_settings()

        def check_frame():
            screen = pygame.display.get_surface()
            image = pygame.image.load(str(settings.background)).convert()
            expected = fit_background(image, settings.size)
            self.assertEqual(pygame.display.get_caption()[0], settings.title)
            self.assertEqual(pygame.image.tobytes(screen, "RGB"),
                             pygame.image.tobytes(expected, "RGB"))

        events = [[], [pygame.event.Event(pygame.QUIT)]]
        with patch.dict(os.environ, {"SDL_VIDEODRIVER": "dummy"}):
            with patch.object(pygame.event, "get", side_effect=events):
                with patch.object(pygame.display, "flip", side_effect=check_frame) as flip:
                    main()
                    flip.assert_called_once()
