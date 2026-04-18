import pygame
import random
import sys

pygame.init()

WIDTH, HEIGHT = 800, 300
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (150, 150, 150)
RED = (220, 50, 50)
GREEN = (50, 200, 50)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Dino Bot Network")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)

class Dino:
    def __init__(self, color=BLACK):
        self.x = 80
        self.y = 220
        self.width = 40
        self.height = 50
        self.vel_y = 0
        self.jumping = False
        self.color = color
        self.alive = True

    def jump(self):
        if not self.jumping:
            self.vel_y = -15
            self.jumping = True

    def update(self):
        if not self.alive:
            return
        self.vel_y += 1
        self.y += self.vel_y
        if self.y >= 220:
            self.y = 220
            self.vel_y = 0
            self.jumping = False

    def draw(self, surface):
        if self.alive:
            pygame.draw.rect(surface, self.color, (self.x, self.y, self.width, self.height))

    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)

class Obstacle:
    def __init__(self, speed):
        self.x = WIDTH
        self.y = 220
        self.width = 20
        self.height = random.randint(30, 60)
        self.speed = speed

    def update(self):
        self.x -= self.speed

    def draw(self, surface):
        pygame.draw.rect(surface, RED, (self.x, self.y + (60 - self.height), self.width, self.height))

    def get_rect(self):
        return pygame.Rect(self.x, self.y + (60 - self.height), self.width, self.height)

def run_game(dinos):
    obstacles = []
    spawn_timer = 0
    spawn_interval = 90
    score = 0
    speed = 7

    running = True
    while running:
        clock.tick(60)
        screen.fill(WHITE)
        pygame.draw.line(screen, BLACK, (0, 270), (WIDTH, 270), 2)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        spawn_timer += 1
        if spawn_timer >= spawn_interval:
            obstacles.append(Obstacle(speed))
            spawn_timer = 0
            spawn_interval = random.randint(60, 120)

        for obs in obstacles:
            obs.update()
        obstacles = [o for o in obstacles if o.x > -50]

        score += 1
        if score % 500 == 0:
            speed += 1

        for dino in dinos:
            if dino.alive:
                if obstacles:
                    nearest = obstacles[0]
                    distance = nearest.x - (dino.x + dino.width)
                    yield {"dino": dino, "distance": distance, "obs_height": nearest.height, "score": score}

        for dino in dinos:
            dino.update()
            for obs in obstacles:
                if dino.alive and dino.get_rect().colliderect(obs.get_rect()):
                    dino.alive = False

        if all(not d.alive for d in dinos):
            running = False

        for obs in obstacles:
            obs.draw(screen)
        for dino in dinos:
            dino.draw(screen)

        score_text = font.render(f"Score: {score}", True, BLACK)
        screen.blit(score_text, (10, 10))
        pygame.display.flip()

    return score