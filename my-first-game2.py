import pygame
import random
import math

pygame.init()

WIDTH, HEIGHT = 900, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Fancy Particle Playground")

clock = pygame.time.Clock()

particles = []

class Particle:
    def __init__(self, x, y):
        self.x = x
        self.y = y

        angle = random.uniform(0, math.pi * 2)
        speed = random.uniform(2, 7)

        self.vx = math.cos(angle) * speed
        self.vy = math.sin(angle) * speed

        self.life = random.randint(60, 100)
        self.max_life = self.life

        self.size = random.randint(4, 8)

        self.hue = random.randint(0,360)

        self.trail = []

    def update(self):

        self.trail.append((self.x, self.y))

        if len(self.trail) > 8:
            self.trail.pop(0)

        self.x += self.vx
        self.y += self.vy

        self.vy += 0.08
        self.vx *= 0.99

        self.life -= 1
        self.hue += 2

    def get_color(self):

        h = self.hue % 360
        c = pygame.Color(0)
        c.hsva = (h, 80, 100, 100)
        return c

    def draw(self, surf):

        if self.life <= 0:
            return

        alpha = int(255 * (self.life / self.max_life))
        color = self.get_color()

        # trail
        for i, pos in enumerate(self.trail):
            r = int(self.size * (i / len(self.trail)))
            if r > 0:
                pygame.draw.circle(surf, color, (int(pos[0]), int(pos[1])), r)

        # glow
        for glow in range(3,0,-1):
            pygame.draw.circle(
                surf,
                color,
                (int(self.x), int(self.y)),
                self.size + glow*3,
                1
            )

        pygame.draw.circle(
            surf,
            color,
            (int(self.x), int(self.y)),
            int(self.size * (self.life/self.max_life))
        )

    def alive(self):
        return self.life > 0


def draw_background(surface, t):

    for y in range(HEIGHT):
        c = int(40 + 40 * math.sin(y * 0.01 + t))
        color = (20, c, 70 + c//2)
        pygame.draw.line(surface, color, (0, y), (WIDTH, y))


running = True
time = 0

while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    mouse = pygame.mouse.get_pos()
    buttons = pygame.mouse.get_pressed()

    if buttons[0]:
        for _ in range(12):
            particles.append(Particle(mouse[0], mouse[1]))

    time += 0.03

    draw_background(screen, time)

    for p in particles:
        p.update()
        p.draw(screen)

    particles = [p for p in particles if p.alive()]

    pygame.display.flip()
    clock.tick(60)

pygame.quit()