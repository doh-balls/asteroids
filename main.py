import sys

from asteroid import Asteroid
from player import Player
from asteroidfield import AsteroidField
from shot import Shot
import pygame
from constants import (
    SCREEN_HEIGHT,
    SCREEN_WIDTH
)
from logger import log_state, log_event


def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    pygame.init()
    # Create Screen object
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    # Create Clock object
    clock = pygame.time.Clock()
    # Instantiate Delta Time variable
    dt = 0.0
    # Create updatable / drawable / asteroids / shots groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    # Add Player class to the relevant groups
    Player.containers = (updatable, drawable)
    # Add Asteroid class to the relevant groups
    Asteroid.containers = (asteroids, updatable, drawable)
    # Add Asteroidfield class to the relevant groups
    AsteroidField.containers = (updatable)
    # Add Shot class to the relevant groups
    Shot.containers = (updatable, drawable, shots)
    # Create an Asteroidfield object
    asteroidfield = AsteroidField()
    # Create a Player object
    player = Player(SCREEN_WIDTH / 2 , SCREEN_HEIGHT / 2)
    # Start game loop
    while True:
        # log current game state
        log_state()
        for event in pygame.event.get():
            # QUIT
            if event.type == pygame.QUIT:
                return
        # Render the screen
        screen.fill("black")
        # Update updatables
        for u in updatable:
            u.update(dt)
        # Check for asteroid collisions
        for a in asteroids:
            if a.collides_with(player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            for s in shots:
                if s.collides_with(a):
                    log_event("asteroid_shot")
                    a.split()
                    s.kill()
        # Draw drawables
        for d in drawable:
            d.draw(screen)
        pygame.display.flip()
        dt = clock.tick(60) / 1000

if __name__ == "__main__":
    main()
