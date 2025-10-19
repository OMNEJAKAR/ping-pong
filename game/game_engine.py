import pygame
from .paddle import Paddle
from .ball import Ball



WHITE = (255, 255, 255)

class GameEngine:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.paddle_width = 10
        self.paddle_height = 100

        self.player = Paddle(10, height // 2 - 50, self.paddle_width, self.paddle_height)
        self.ai = Paddle(width - 20, height // 2 - 50, self.paddle_width, self.paddle_height)
        self.ball = Ball(width // 2, height // 2, 7, 7, width, height)

        self.player_score = 0
        self.ai_score = 0
        self.target_score = 5

        self.font = pygame.font.SysFont("Arial", 30)
        self.big_font = pygame.font.SysFont("Arial", 60)
        self.game_over = False

    def handle_input(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            self.player.move(-self.player.speed, self.height)
        if keys[pygame.K_s]:
            self.player.move(self.player.speed, self.height)

    def update(self):
        if self.game_over:
            return

        self.ball.move()

        # Paddle collisions
        if self.ball.rect().colliderect(self.player.rect()):
            self.ball.x = self.player.x + self.player.width
            self.ball.velocity_x *= -1
            self.ball.paddle_hit_sound.play()

        elif self.ball.rect().colliderect(self.ai.rect()):
            self.ball.x = self.ai.x - self.ball.width
            self.ball.velocity_x *= -1
            self.ball.paddle_hit_sound.play()

        # Scoring
        if self.ball.x <= 0:
            self.ai_score += 1
            self.ball.reset()
        elif self.ball.x + self.ball.width >= self.width:
            self.player_score += 1
            self.ball.reset()

        # code Check game over
        if self.player_score >= self.target_score or self.ai_score >= self.target_score:
            self.game_over = True

        # AI tracking
        if self.ball.y < self.ai.y + self.ai.height // 2:
            self.ai.move(-self.ai.speed, self.height)
        elif self.ball.y > self.ai.y + self.ai.height // 2:
            self.ai.move(self.ai.speed, self.height)

    def render(self, screen):
        screen.fill((0, 0, 0))
        pygame.draw.rect(screen, WHITE, self.player.rect())
        pygame.draw.rect(screen, WHITE, self.ai.rect())
        pygame.draw.ellipse(screen, WHITE, self.ball.rect())
        pygame.draw.aaline(screen, WHITE, (self.width // 2, 0), (self.width // 2, self.height))


        player_text = self.font.render(str(self.player_score), True, WHITE)
        ai_text = self.font.render(str(self.ai_score), True, WHITE)
        screen.blit(player_text, (self.width // 4, 20))
        screen.blit(ai_text, (self.width * 3 // 4, 20))


        if self.game_over:
            winner = "Player Wins!" if self.player_score >= self.target_score else "AI Wins!"
            text = self.big_font.render(winner, True, WHITE)
            screen.blit(text, (self.width // 2 - text.get_width() // 2, self.height // 2 - 100))

            options = self.font.render("Press 3 / 5 / 7 for Best of X, or ESC to Exit", True, WHITE)
            screen.blit(options, (self.width // 2 - options.get_width() // 2, self.height // 2 + 40))

    def handle_replay_input(self):
        if not self.game_over:
            return

        keys = pygame.key.get_pressed()
        if keys[pygame.K_3]:
            self.target_score = 2
            self.reset_game()
        elif keys[pygame.K_5]:
            self.target_score = 3
            self.reset_game()
        elif keys[pygame.K_7]:
            self.target_score = 4
            self.reset_game()
        elif keys[pygame.K_ESCAPE]:
            pygame.quit()
            exit()

    def reset_game(self):
        self.player_score = 0
        self.ai_score = 0
        self.ball.reset()
        self.game_over = False
