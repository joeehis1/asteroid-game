import pygame
from constants import *
from player import Player
from asteroid import Asteroid, Shot
from asteroidfield import AsteroidField
import sys



def main():
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    pygame.init()
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    
    clock_obj = pygame.time.Clock()
    dt = 0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    Player.containers = ( updatable, drawable)
    Shot.containers = (updatable, drawable, shots)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
    asteroid_field = AsteroidField()


    while(True):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        # player.update(dt)
        # player.draw(screen)
        
        

        updatable.update(dt)
        for asteroid in asteroids:
            #to check collision and make updates accordingly
            if asteroid.collides_with(player):
                sys.exit()
            for s in shots:
                if asteroid.collides_with(s):
                    asteroid.split()
                    s.kill()
  
        for p in drawable:
            p.draw(screen)

        pygame.display.flip()
        delta_time = clock_obj.tick(60)
        dt = delta_time / 1000



if __name__ == "__main__":
    main()
