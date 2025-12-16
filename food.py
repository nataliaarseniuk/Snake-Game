import pygame
from segment import Segment
from drawable import Drawable

class Food(Drawable):

    def __init__(self, x=200, y=200) :
        Segment.__init__(self, x, y)

    def draw(self, screen):
        pygame.draw.rect(screen, (0,255,0), (self.x, self.y, 40, 40))

   