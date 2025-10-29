
from circleshape import CircleShape
import pygame, random
from constants import *


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        self.radius = radius
        
    
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, 1)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        # if(self.radius <= ASTEROID_MIN_RADIUS): return
        rand_angle = random.uniform(20, 50)
        vector_1 = self.velocity.rotate(rand_angle)
        vector_2 = self.velocity.rotate(-rand_angle)
        # print(vector_1, vector_2)
        new_rad = self.radius - ASTEROID_MIN_RADIUS
        Asteroid(self.position.x, self.position.y, new_rad).velocity = vector_1 * 1.2
        Asteroid(self.position.x, self.position.y, new_rad).velocity = vector_2 * 1.2
        




class Shot(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, SHOT_RADIUS)

    def draw(self, screen):
        pygame.draw.circle(screen, 'white', self.position, self.radius)

    def update(self, dt):
        self.position += self.velocity * dt