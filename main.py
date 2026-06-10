import pygame
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_state
from player import Player





def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    dt = 0.0
    clock = pygame.time.Clock()

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    

    # Player is the name of the class, not an instance of it
    # This must be done before any Player objects are created
    

    while True:
        
        dt = clock.tick(60) / 1000
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        

        for thing in updatable:
            thing.update(dt)
        screen.fill("black")
        for thing in drawable:
            thing.draw(screen)
        
        #drawable.draw(screen)
        #updatable.update(dt)
        pygame.display.flip()
        
        dt

if __name__ == "__main__":
    main()
