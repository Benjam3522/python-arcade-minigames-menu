import pygame, random

def main():
    pygame.init()
    WIDTH, HEIGHT = 600, 400
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    clock = pygame.time.Clock()

    target = pygame.Rect(random.randint(50, WIDTH-50), random.randint(50, HEIGHT-50), 40, 40)
    score = 0
    font = pygame.font.SysFont(None, 40)
    running = True

    while running:
        screen.fill((255, 255, 255))
        pygame.draw.ellipse(screen, (255, 0, 0), target)
        text = font.render(f"Score: {score}", True, (0, 0, 0))
        screen.blit(text, (10, 10))
        pygame.display.update()
        clock.tick(60)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.MOUSEBUTTONDOWN:
                if target.collidepoint(event.pos):
                    score += 1
                    target.x = random.randint(50, WIDTH-50)
                    target.y = random.randint(50, HEIGHT-50)