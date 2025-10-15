import pygame
import random
from circleshape import CircleShape
from constants import *

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, 2)
    
    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        
        # spawn new asteroids
        # randomize the angle of the split, split in two 
        angle = random.uniform(20, 50)
        nradius = self.radius - ASTEROID_MIN_RADIUS

        for _ in range(2):
            vec = self.velocity.rotate(angle)
            asteroid = Asteroid(self.position.x, self.position.y, nradius)
            asteroid.velocity = vec * 1.2
            angle *= -1