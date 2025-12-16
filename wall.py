import pygame
from segment import Segment
from drawable import Drawable
import random

class Wall(Drawable):

    def __init__(self, count: int = 3):
        self.segments = []
        for _ in range(count):
            x = random.randint(0, 20 - 1) * 40
            y = random.randint(0, 20 - 1) * 40
            seg = Segment(x, y)
            # avoid duplicates
            if seg not in self.segments:   
                self.segments.append(seg)

    def draw(self,screen):
        for segment in self.segments:
           pygame.draw.rect(screen, (52,50,168), (segment.x, segment.y,40,40))

   