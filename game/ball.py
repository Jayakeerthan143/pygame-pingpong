import pygame
import random
import os

class Ball:
    def __init__(self, x, y, width, height, screen_width, screen_height):
        self.original_x = x
        self.original_y = y
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.velocity_x = random.choice([-5, 5])
        self.velocity_y = random.choice([-3, 3])

        # Load sounds (with volume and fail-safe)
        sound_path = os.path.join("assets", "sounds")
        try:
            self.sound_paddle = pygame.mixer.Sound(os.path.join(sound_path, "paddle_hit.wav"))
            self.sound_wall = pygame.mixer.Sound(os.path.join(sound_path, "wall_bounce.wav"))
            self.sound_paddle.set_volume(0.5)
            self.sound_wall.set_volume(0.4)
        except Exception:
            self.sound_paddle = None
            self.sound_wall = None

        # Prevent repeated collision sound
        self.last_hit_by = None

    def move(self, player, ai):
        self.x += self.velocity_x
        self.y += self.velocity_y

        # --- Wall Bounce ---
        if self.y <= 0 or self.y + self.height >= self.screen_height:
            self.velocity_y *= -1
            if self.sound_wall:
                self.sound_wall.play()

        # --- Paddle Bounce ---
        if self.rect().colliderect(player.rect()):
            if self.last_hit_by != "player":  # play once per hit
                self.velocity_x = abs(self.velocity_x)
                if self.sound_paddle:
                    self.sound_paddle.play()
                self.last_hit_by = "player"

        elif self.rect().colliderect(ai.rect()):
            if self.last_hit_by != "ai":  # play once per hit
                self.velocity_x = -abs(self.velocity_x)
                if self.sound_paddle:
                    self.sound_paddle.play()
                self.last_hit_by = "ai"

        else:
            self.last_hit_by = None  # reset once ball not touching

    def reset(self, center_x=None, center_y=None):
        """Reset to given or original center and random serve direction."""
        self.x = center_x if center_x is not None else self.original_x
        self.y = center_y if center_y is not None else self.original_y
        self.velocity_x = random.choice([-5, 5])
        self.velocity_y = random.choice([-3, 3])
        self.last_hit_by = None

    def rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)
