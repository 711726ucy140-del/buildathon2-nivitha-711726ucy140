"""
Anti-Gravity Simulation using Pygame
Controls:
  SPACE       -> Toggle gravity (Normal <-> Anti-Gravity)
  Mouse Click -> Add a new ball
  UP/DOWN     -> Increase / decrease gravity strength
  R           -> Reset
  ESC         -> Quit
"""
import random
import pygame

pygame.init()

WIDTH, HEIGHT = 900, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Anti-Gravity Simulation")
clock = pygame.time.Clock()
font = pygame.font.SysFont("arial", 22)

BOUNCE = 0.85      # energy kept after hitting wall
FRICTION = 0.999   # air resistance


class Ball:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.radius = random.randint(12, 30)
        self.vx = random.uniform(-4, 4)
        self.vy = random.uniform(-4, 4)
        self.color = (random.randint(80, 255),
                      random.randint(80, 255),
                      random.randint(80, 255))

    def update(self, g):
        self.vy += g                      # gravity acts on y velocity
        self.vx *= FRICTION
        self.vy *= FRICTION
        self.x += self.vx
        self.y += self.vy

        # wall collisions
        if self.x - self.radius < 0:
            self.x = self.radius
            self.vx = -self.vx * BOUNCE
        elif self.x + self.radius > WIDTH:
            self.x = WIDTH - self.radius
            self.vx = -self.vx * BOUNCE
        if self.y - self.radius < 0:
            self.y = self.radius
            self.vy = -self.vy * BOUNCE
        elif self.y + self.radius > HEIGHT:
            self.y = HEIGHT - self.radius
            self.vy = -self.vy * BOUNCE

    def draw(self, surface):
        pygame.draw.circle(surface, self.color, (int(self.x), int(self.y)), self.radius)
        pygame.draw.circle(surface, (255, 255, 255), (int(self.x), int(self.y)), self.radius, 2)


def make_balls(n=12):
    return [Ball(random.randint(50, WIDTH - 50), random.randint(50, HEIGHT - 50))
            for _ in range(n)]


balls = make_balls()
gravity = 0.4
anti_gravity = False
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
            elif event.key == pygame.K_SPACE:
                anti_gravity = not anti_gravity
            elif event.key == pygame.K_UP:
                gravity = min(gravity + 0.1, 2.0)
            elif event.key == pygame.K_DOWN:
                gravity = max(gravity - 0.1, 0.1)
            elif event.key == pygame.K_r:
                balls = make_balls()
        elif event.type == pygame.MOUSEBUTTONDOWN:
            balls.append(Ball(*event.pos))

    g = -gravity if anti_gravity else gravity

    # background changes with mode
    screen.fill((10, 10, 40) if anti_gravity else (30, 30, 30))

    for ball in balls:
        ball.update(g)
        ball.draw(screen)

    mode = "ANTI-GRAVITY (balls float up)" if anti_gravity else "NORMAL GRAVITY (balls fall)"
    screen.blit(font.render(f"Mode: {mode}", True, (255, 255, 255)), (15, 10))
    screen.blit(font.render(f"Gravity strength: {gravity:.1f}   Balls: {len(balls)}",
                            True, (200, 200, 200)), (15, 38))
    screen.blit(font.render("SPACE: toggle | Click: add ball | UP/DOWN: strength | R: reset",
                            True, (160, 160, 160)), (15, HEIGHT - 30))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()