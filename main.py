from player import Player
import pygame
from constants import (
    SCREEN_HEIGHT,
    SCREEN_WIDTH
)
from logger import log_state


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
    # Create updatable / drawable groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    # Add Player class to the groups
    Player.containers = (updatable, drawable)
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
        for d in drawable:
            d.draw(screen)
        pygame.display.flip()
        dt = clock.tick(60) / 1000

if __name__ == "__main__":
    main()
