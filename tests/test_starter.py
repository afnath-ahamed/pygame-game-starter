import unittest

import pygame

from game.app import fit_background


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
