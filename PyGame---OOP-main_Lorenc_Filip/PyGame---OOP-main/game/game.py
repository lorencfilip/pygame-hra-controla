from os import name
import pygame
from config import *
from game.player import Player
from game.platform import Platform
from game.coin import Coin
import random


class Game:
    def __init__(self, screen):
        self.screen = screen
        self.clock = pygame.time.Clock()
        self.running = True

        self.all_sprites = pygame.sprite.Group()
        self.platform = pygame.sprite.Group()

        self.player = Player(100, 100)
        self.all_sprites.add(self.player)

        ground = Platform(0, SCREEN_HEIGHT - 40, SCREEN_WIDTH, 40)
        self.platform.add(ground)
        self.all_sprites.add(ground)

        # --- PLATFORMY ---

        p1 = Platform(50, 450, 200, 20)                       # vlevo, 50 px od okraje
        p2 = Platform(SCREEN_WIDTH // 2 - 100, 300, 200, 20)  # uprostřed, výš
        p3 = Platform(SCREEN_WIDTH - 250 - 50, 450, 200, 20)  # vpravo, 50 px od okraje


        self.platform.add(ground, p1, p2, p3)
        self.all_sprites.add(ground, p1, p2, p3)

        # --- TADY PŘIJDE GENEROVÁNÍ MINCÍ ---

        self.coins = pygame.sprite.Group()

        platform_list = [ground, p1, p2, p3]

        for i in range(5):
            platform = random.choice(platform_list)

            x = random.randint(platform.rect.left + 20, platform.rect.right - 20)
            y = platform.rect.top - 15

            coin = Coin(x, y)
            self.coins.add(coin)
            self.all_sprites.add(coin)

    def handle_events(self):
        for event in pygame.event.get():
            evt_name = pygame.event.event_name(event.type)

            if event.type == pygame.QUIT:
                self.running = False

            if event.type in (pygame.KEYDOWN, pygame.KEYUP):
                evt_key = pygame.key.name(event.key)
                print(f"{evt_name}: {evt_key}")

            elif event.type == pygame.MOUSEMOTION:
                print(f"{evt_name}: {event.pos}")

            elif event.type in (pygame.MOUSEBUTTONDOWN, pygame.MOUSEBUTTONUP):
                print(f"{evt_name}: {event.button} at {event.pos}")
    
    def update(self):
        game_over = self.player.update(self.platform)
        if game_over:
            self.running = False

        collected = pygame.sprite.spritecollide(self.player, self.coins, dokill=True)

        if collected:
            print(f"Sebral jsi {len(collected)} minci!")

        # výhra
        if len(self.coins) == 0:
            print("Vyhrál jsi!")
            self.running = False


    def draw(self):
        self.screen.fill(SKY_BLUE)
        
        for sprite in self.all_sprites:
            sprite.draw(self.screen)
        
        pygame.display.flip()



    def run(self):
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)
