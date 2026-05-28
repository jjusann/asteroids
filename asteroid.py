import pygame
import random
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event

class Asteroid(CircleShape):
    
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)
 
    def draw(self, screen: pygame.Surface) -> None: 
        pygame.draw.circle(
            screen, 
            "white",
            (int(self.position.x), int(self.position.y)), 
            self.radius,
            LINE_WIDTH
        )
    def update(self, dt: float) -> None: 
        self.position += self.velocity * dt