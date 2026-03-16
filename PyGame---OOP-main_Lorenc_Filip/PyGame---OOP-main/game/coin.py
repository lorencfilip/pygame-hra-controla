import pygame
import os
from config import *

class Coin(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()

        image_loaded = False

        # názvy souborů, které můžeš mít ve složce img
        for name in ["coin", "Coin", "gold_coin", "mince"]:
            for ext in ["png", "jpg", "jpeg", "webp"]:
                try:
                    path = os.path.join("img", "coin.png")
                    self.image = pygame.image.load(path).convert_alpha()
                    self.image = pygame.transform.scale(self.image, (COIN_SIZE, COIN_SIZE))
                    image_loaded = True
                    break
                except:
                    continue
            if image_loaded:
                break

        # fallback – kdyby obrázek neexistoval
        if not image_loaded:
            self.image = pygame.Surface((COIN_SIZE, COIN_SIZE), pygame.SRCALPHA)
            pygame.draw.circle(self.image, (255, 215, 0), (COIN_SIZE//2, COIN_SIZE//2), COIN_SIZE//2)

        self.rect = self.image.get_rect(center=(x, y))

    def draw(self, screen):
        screen.blit(self.image, self.rect)