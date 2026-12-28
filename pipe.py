import pygame as pg
from random import randint


class Pipe:
    def __init__(self, scale_factor, speed, screen_width=600, gap=200):
        self.img_bottom = pg.transform.scale_by(
            pg.image.load("assets/pipeup.png").convert_alpha(), scale_factor
        )
        self.img_top = pg.transform.scale_by(
            pg.image.load("assets/pipedown.png").convert_alpha(), scale_factor
        )

        self.rect_bottom = self.img_bottom.get_rect()
        self.rect_top = self.img_top.get_rect()

        self.rect_bottom.x = screen_width
        self.rect_bottom.y = randint(250, 520)

        self.rect_top.x = screen_width
        self.rect_top.y = self.rect_bottom.y - gap - self.rect_bottom.height

        self.speed = speed
        self.passed = False

    def draw(self, surface):
        surface.blit(self.img_bottom, self.rect_bottom)
        surface.blit(self.img_top, self.rect_top)

    def update(self, dt):
        move_x = int(self.speed * dt)
        self.rect_bottom.x -= move_x
        self.rect_top.x -= move_x