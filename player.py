import pygame
from circleshape import CircleShape
from shot import Shot
from constants import LINE_WIDTH, PLAYER_RADIUS, PLAYER_SHOOT_COOLDOWN_SECONDS, PLAYER_SHOOT_SPEED, PLAYER_SPEED, PLAYER_TURN_SPEED


class Player(CircleShape):

    def __init__(self, x: float, y: float) -> None:
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0
        self.shot_cooldown = 0

    def triangle(self) -> list[pygame.Vector2]:
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.polygon(screen, "white", self.triangle(), LINE_WIDTH)

    def rotate(self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt

    def update(self, dt: float) -> None:
        keys = pygame.key.get_pressed()
        # Update shot cooldown
        self.shot_cooldown -= dt

        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(-dt)
        if keys[pygame.K_SPACE]:
            if self.shot_cooldown > 0:
                pass
            else:
                self.shot_cooldown = PLAYER_SHOOT_COOLDOWN_SECONDS
                self.shoot()

    def move(self, dt):
        # Create a unit vector pointing straight down from (0, 0) to (0, 1)
        unit_vector = pygame.Vector2(0, 1)
        # Rotate the vector by the players rotation so it's pointing in the same direction as the player
        rotated_vector = unit_vector.rotate(self.rotation)
        # Multiply by the PLAYER_SPEED * dt to represent the length the player should move within the current frame
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
        # Add the vector to the players position to move them
        self.position += rotated_with_speed_vector

    def shoot(self) -> None:
        # Create a new shot object instance
        shot = Shot(self.position[0], self.position[1])
        # Create a unit vector pointing straight down from (0, 0) to (0, 1)
        shot_position_vector = pygame.Vector2(0, 1)
        # Rotate the vector by the players rotation so it's pointing in the same direction as the player
        rotated_shot_vector = shot_position_vector.rotate(self.rotation)
        # Multiply by the PLAYER_SHOOT_SPEED
        rotated_shot_vector_with_speed = rotated_shot_vector * PLAYER_SHOOT_SPEED
        # Set the shots velocity
        shot.velocity = rotated_shot_vector_with_speed
