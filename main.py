import os
import sys
import time
import pygame as pg
from bird import Bird
from pipe import Pipe

pg.init()

HIGHSCORE_FILE = "highscore.txt"


class FlappyBirdGame:
    def __init__(self):
        self.width = 600
        self.height = 768
        self.scale_factor = 1.5
        self.ground_y = 570

        self.screen = pg.display.set_mode((self.width, self.height))
        pg.display.set_caption("Flappy Bird | by Unmukt Raaj")
        self.clock = pg.time.Clock()

        self.base_speed = 200
        self.move_speed = self.base_speed
        self.score = 0
        self.high_score = self._load_high_score()

        # Fonts
        self.title_font = pg.font.Font("assets/font.ttf", 36)
        self.font = pg.font.Font("assets/font.ttf", 22)
        self.small_font = pg.font.Font("assets/font.ttf", 15)

        self.bird = Bird(self.scale_factor)
        self.pipes = []
        self.pipe_spawn_timer = 71

        self.running_game = False
        self.game_over = False
        self.paused = False

        self.restart_btn = pg.Rect(self.width // 2 - 125, 430, 250, 52)
        self._load_environment()

    def _load_high_score(self):
        if os.path.exists(HIGHSCORE_FILE):
            try:
                with open(HIGHSCORE_FILE, "r") as f:
                    return int(f.read().strip())
            except ValueError:
                return 0
        return 0

    def _save_high_score(self):
        with open(HIGHSCORE_FILE, "w") as f:
            f.write(str(self.high_score))

    def _load_environment(self):
        self.bg_img = pg.transform.scale_by(
            pg.image.load("assets/bg.png").convert(), self.scale_factor
        )
        ground_img = pg.transform.scale_by(
            pg.image.load("assets/ground.png").convert(), self.scale_factor
        )
        self.ground1_img = ground_img
        self.ground2_img = ground_img

        self.ground1_rect = self.ground1_img.get_rect(topleft=(0, self.ground_y))
        self.ground2_rect = self.ground2_img.get_rect(
            topleft=(self.ground1_rect.right, self.ground_y)
        )

    def restart(self):
        self.score = 0
        self.move_speed = self.base_speed
        self.pipes.clear()
        self.pipe_spawn_timer = 71
        self.bird.reset()
        self.running_game = False
        self.game_over = False
        self.paused = False

    def handle_events(self, dt):
        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()
                sys.exit()

            if event.type == pg.KEYDOWN:
                if event.key == pg.K_p and self.running_game and not self.game_over:
                    self.paused = not self.paused

                if not self.game_over and not self.paused:
                    if event.key == pg.K_RETURN and not self.running_game:
                        self.running_game = True
                        self.bird.active = True
                    elif event.key == pg.K_SPACE and self.running_game:
                        self.bird.flap(dt)
                elif self.game_over and event.key in (pg.K_r, pg.K_SPACE, pg.K_RETURN):
                    self.restart()

            if event.type == pg.MOUSEBUTTONUP and self.game_over:
                if self.restart_btn.collidepoint(pg.mouse.get_pos()):
                    self.restart()

    def update(self, dt):
        if self.paused or self.game_over or not self.running_game:
            return

        # Scroll ground
        shift = int(self.move_speed * dt)
        self.ground1_rect.x -= shift
        self.ground2_rect.x -= shift

        if self.ground1_rect.right <= 0:
            self.ground1_rect.x = self.ground2_rect.right
        if self.ground2_rect.right <= 0:
            self.ground2_rect.x = self.ground1_rect.right

        # Spawn pipes
        if self.pipe_spawn_timer > 70:
            self.pipes.append(Pipe(self.scale_factor, self.move_speed, self.width))
            self.pipe_spawn_timer = 0
        self.pipe_spawn_timer += 1

        # Update & clean up pipes
        for pipe in self.pipes:
            pipe.speed = self.move_speed
            pipe.update(dt)

        if self.pipes and self.pipes[0].rect_bottom.right < 0:
            self.pipes.pop(0)

        # Update bird
        self.bird.update(dt)

    def check_score_and_collisions(self):
        if self.game_over or not self.running_game:
            return

        if self.bird.rect.bottom >= self.ground_y:
            self._trigger_game_over()
            return

        for pipe in self.pipes:
            if (
                self.bird.rect.colliderect(pipe.rect_bottom)
                or self.bird.rect.colliderect(pipe.rect_top)
            ):
                self._trigger_game_over()
                return

            if not pipe.passed and self.bird.rect.left > pipe.rect_bottom.right:
                pipe.passed = True
                self.score += 1
                if self.score > self.high_score:
                    self.high_score = self.score
                    self._save_high_score()
                if self.score % 5 == 0:
                    self.move_speed += 15

    def _trigger_game_over(self):
        self.game_over = True
        self.running_game = False
        self.bird.active = False

    def _draw_overlay(self, alpha=130):
        overlay = pg.Surface((self.width, self.height), pg.SRCALPHA)
        overlay.fill((15, 23, 42, alpha))
        self.screen.blit(overlay, (0, 0))

    def _draw_hud(self):
        hud_surf = pg.Surface((210, 68), pg.SRCALPHA)
        pg.draw.rect(hud_surf, (15, 23, 42, 165), hud_surf.get_rect(), border_radius=12)
        pg.draw.rect(hud_surf, (255, 255, 255, 80), hud_surf.get_rect(), width=2, border_radius=12)
        self.screen.blit(hud_surf, (16, 16))

        score_surf = self.font.render(f"SCORE: {self.score}", True, (255, 255, 255))
        high_surf = self.small_font.render(f"BEST: {self.high_score}", True, (255, 215, 0))
        self.screen.blit(score_surf, (32, 26))
        self.screen.blit(high_surf, (32, 56))

    def draw(self):
        self.screen.blit(self.bg_img, (0, -280))
        for pipe in self.pipes:
            pipe.draw(self.screen)

        self.screen.blit(self.ground1_img, self.ground1_rect)
        self.screen.blit(self.ground2_img, self.ground2_rect)
        self.screen.blit(self.bird.image, self.bird.rect)

        if self.running_game and not self.game_over:
            self._draw_hud()

        # Start Screen UI
        if not self.running_game and not self.game_over:
            self._draw_overlay(alpha=90)
            title_shadow = self.title_font.render("FLAPPY BIRD", True, (15, 23, 42))
            title_text = self.title_font.render("FLAPPY BIRD", True, (255, 215, 0))
            self.screen.blit(title_shadow, title_shadow.get_rect(center=(self.width // 2 + 3, 253)))
            self.screen.blit(title_text, title_text.get_rect(center=(self.width // 2, 250)))

            prompt_box = pg.Rect(self.width // 2 - 175, 315, 350, 50)
            pg.draw.rect(self.screen, (15, 23, 42, 200), prompt_box, border_radius=10)
            pg.draw.rect(self.screen, (255, 215, 0), prompt_box, width=2, border_radius=10)
            start_msg = self.small_font.render("PRESS ENTER TO START", True, (255, 255, 255))
            self.screen.blit(start_msg, start_msg.get_rect(center=prompt_box.center))

            ctrl_msg = self.small_font.render("SPACE: Flap  |  P: Pause", True, (226, 232, 240))
            self.screen.blit(ctrl_msg, ctrl_msg.get_rect(center=(self.width // 2, 395)))

        # Pause Overlay UI
        if self.paused:
            self._draw_overlay(alpha=140)
            pause_box = pg.Rect(self.width // 2 - 150, 290, 300, 90)
            pg.draw.rect(self.screen, (30, 41, 59), pause_box, border_radius=14)
            pg.draw.rect(self.screen, (255, 215, 0), pause_box, width=2, border_radius=14)
            pause_msg = self.font.render("PAUSED", True, (255, 215, 0))
            resume_msg = self.small_font.render("Press P to Resume", True, (226, 232, 240))
            self.screen.blit(pause_msg, pause_msg.get_rect(center=(self.width // 2, 322)))
            self.screen.blit(resume_msg, resume_msg.get_rect(center=(self.width // 2, 355)))

        # Game Over Card UI
        if self.game_over:
            self._draw_overlay(alpha=155)
            card = pg.Rect(self.width // 2 - 170, 210, 340, 300)
            pg.draw.rect(self.screen, (30, 41, 59), card, border_radius=18)
            pg.draw.rect(self.screen, (255, 85, 85), card, width=3, border_radius=18)

            over_msg = self.title_font.render("GAME OVER", True, (255, 85, 85))
            self.screen.blit(over_msg, over_msg.get_rect(center=(self.width // 2, 265)))

            score_msg = self.font.render(f"Score: {self.score}", True, (255, 255, 255))
            best_msg = self.font.render(f"Best: {self.high_score}", True, (255, 215, 0))
            self.screen.blit(score_msg, score_msg.get_rect(center=(self.width // 2, 330)))
            self.screen.blit(best_msg, best_msg.get_rect(center=(self.width // 2, 375)))

            pg.draw.rect(self.screen, (16, 185, 129), self.restart_btn, border_radius=10)
            restart_msg = self.small_font.render("RESTART (R / Click)", True, (255, 255, 255))
            self.screen.blit(restart_msg, restart_msg.get_rect(center=self.restart_btn.center))

    def run(self):
        last_time = time.time()
        while True:
            now = time.time()
            dt = now - last_time
            last_time = now

            self.handle_events(dt)
            self.update(dt)
            self.check_score_and_collisions()
            self.draw()

            pg.display.update()
            self.clock.tick(60)


if __name__ == "__main__":
    FlappyBirdGame().run()