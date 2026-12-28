import pygame as pg


class Bird(pg.sprite.Sprite):
    def __init__(self, scale_factor):
        super().__init__()
        self.scale = scale_factor
        self.frames = [
            self._create_bird_surface(wing_up=True),
            self._create_bird_surface(wing_up=False),
        ]
        self.frame_index = 0
        self.image = self.frames[self.frame_index]
        self.rect = self.image.get_rect(center=(100, 100))

        self.velocity_y = 0
        self.gravity = 10
        self.flap_power = 250
        self.anim_timer = 0
        self.active = False

    def _create_bird_surface(self, wing_up=True):
        w = int(34 * self.scale)
        h = int(24 * self.scale)
        surf = pg.Surface((w, h), pg.SRCALPHA)

        # Body (sleek golden-yellow oval with dark outline)
        body_rect = pg.Rect(int(2 * self.scale), int(2 * self.scale), int(26 * self.scale), int(20 * self.scale))
        pg.draw.ellipse(surf, (255, 204, 0), body_rect)
        pg.draw.ellipse(surf, (15, 23, 42), body_rect, width=2)

        # Belly highlight
        belly_rect = pg.Rect(int(6 * self.scale), int(12 * self.scale), int(18 * self.scale), int(8 * self.scale))
        pg.draw.ellipse(surf, (255, 235, 130), belly_rect)

        # Wing (animates up and down)
        if wing_up:
            wing_rect = pg.Rect(int(5 * self.scale), int(5 * self.scale), int(13 * self.scale), int(8 * self.scale))
        else:
            wing_rect = pg.Rect(int(5 * self.scale), int(11 * self.scale), int(13 * self.scale), int(8 * self.scale))
        pg.draw.ellipse(surf, (255, 140, 0), wing_rect)
        pg.draw.ellipse(surf, (15, 23, 42), wing_rect, width=2)

        # Eye
        eye_center = (int(21 * self.scale), int(8 * self.scale))
        pg.draw.circle(surf, (255, 255, 255), eye_center, int(5 * self.scale))
        pg.draw.circle(surf, (15, 23, 42), eye_center, int(5 * self.scale), width=1)
        pg.draw.circle(surf, (15, 23, 42), (eye_center[0] + int(2 * self.scale), eye_center[1]), int(2 * self.scale))

        # Beak
        beak_pts = [
            (int(26 * self.scale), int(10 * self.scale)),
            (int(33 * self.scale), int(13 * self.scale)),
            (int(26 * self.scale), int(16 * self.scale)),
        ]
        pg.draw.polygon(surf, (239, 68, 68), beak_pts)
        pg.draw.polygon(surf, (15, 23, 42), beak_pts, width=1)

        return surf

    def update(self, dt):
        if not self.active:
            return

        self._animate()
        self._apply_gravity(dt)

        if self.rect.y <= 0:
            self.rect.y = 0
            self.velocity_y = 0

    def _apply_gravity(self, dt):
        self.velocity_y += self.gravity * dt
        self.rect.y += self.velocity_y

    def flap(self, dt):
        if self.rect.y > 0:
            self.velocity_y = -self.flap_power * dt

    def _animate(self):
        self.anim_timer += 1
        if self.anim_timer >= 6:
            self.frame_index = 1 - self.frame_index
            self.image = self.frames[self.frame_index]
            self.anim_timer = 0

    def reset(self):
        self.rect.center = (100, 100)
        self.velocity_y = 0
        self.anim_timer = 0
        self.active = False