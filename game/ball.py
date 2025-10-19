import pygame
import random
import numpy as np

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

        if not pygame.mixer.get_init():
            pygame.mixer.init(frequency=44100, size=-16, channels=2, buffer=512)

        self.paddle_hit_sound = self.generate_tone(500, 100)
        self.wall_bounce_sound = self.generate_tone(300, 100)
        self.score_sound = self.generate_tone(700, 200)

    def generate_tone(self, frequency=440, duration_ms=100):
        """Generate stereo tone for pygame."""
        sample_rate = 44100
        n_samples = int(sample_rate * duration_ms / 1000)
        t = np.linspace(0, duration_ms / 1000, n_samples, False)
        wave = 32767 * 0.5 * np.sin(2 * np.pi * frequency * t)
        wave = wave.astype(np.int16)


        stereo_wave = np.column_stack([wave, wave])
        return pygame.sndarray.make_sound(stereo_wave)

    def move(self):
        self.x += self.velocity_x
        self.y += self.velocity_y

    
        if self.y <= 0 or self.y + self.height >= self.screen_height:
            self.velocity_y *= -1
            self.wall_bounce_sound.play()

    def check_collision(self, player, ai):
        if self.rect().colliderect(player.rect()):
            self.velocity_x *= -1
            self.paddle_hit_sound.play()
            self.x = player.x + player.width
        elif self.rect().colliderect(ai.rect()):
            self.velocity_x *= -1
            self.paddle_hit_sound.play()
            self.x = ai.x - self.width

    def reset(self):
        self.x = self.original_x
        self.y = self.original_y
        self.velocity_x *= -1
        self.velocity_y = random.choice([-3, 3])
        self.score_sound.play()

    def rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)
