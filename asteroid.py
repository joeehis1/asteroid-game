
from circleshape import CircleShape
import pygame
from constants import *


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        self.radius = radius
        
    
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, 1)

    def update(self, dt):
        self.position += self.velocity * dt



class Shot(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, SHOT_RADIUS)

    def draw(self, screen):
        pygame.draw.circle(screen, 'white', self.position, self.radius)

    def update(self, dt):
        self.position += self.velocity * dt