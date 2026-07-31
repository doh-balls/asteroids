from constants import LINE_WIDTH
import pygame
from circleshape import CircleShape
from constants import *
from logger import log_event
import random


class Asteroid(CircleShape):

    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.position += (self.velocity * dt)

    def split(self) -> None:
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            new_angle = random.uniform(20, 50)
            new_asteroid_radius = self.radius - ASTEROID_MIN_RADIUS
            new_asteroid_1_velocity_vector = self.velocity.rotate(new_angle)
            new_asteroid_2_velocity_vector = self.velocity.rotate(-new_angle)
            new_asteroid_1 = Asteroid(self.position[0], self.position[1], new_asteroid_radius)
            new_asteroid_2 = Asteroid(self.position[0], self.position[1], new_asteroid_radius)
            new_asteroid_1.velocity = new_asteroid_1_velocity_vector * 1.2
            new_asteroid_2.velocity = new_asteroid_2_velocity_vector * 1.2
