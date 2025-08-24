import pygame, random

def main():
    pygame.init()
    WIDTH, HEIGHT = 600, 400
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    clock = pygame.time.Clock()

    player = pygame.Rect(WIDTH//2, HEIGHT-50, 50, 50)
    block = pygame.Rect(random.randint(0, WIDTH-50), 0, 50, 50)
    speed = 5
    score = 0
    font = pygame.font.SysFont(None, 40)

    running  = True
    while running:
        screen.fill((255, 255, 255))
        pygame.draw.rect(screen, (0, 0, 255), player)
        pygame.draw.rect(screen, (255, 0, 0), block)
        text = font.render(f"Score: {score}", True, (0, 0, 0))
        screen.blit(text, (10, 10))
        pygame.display.update()
        clock.tick(60)

        block.y += speed
        if block.y > HEIGHT:
            block.y = 0
            block.x = random.randint(0, WIDTH-50)
            score += 1
            speed += 0.5

        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and player.x > 0: player.x -= 5
        if keys[pygame.K_RIGHT] and player.x < WIDTH-50: player.x += 5

        if player.colliderect(block):
            print(f"Game Over! Final Score: {score}")
            running = False

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False