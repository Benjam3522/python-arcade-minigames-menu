import pygame, random, time

def main():
    pygame.init()
    WIDTH, HEIGHT = 600, 400
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    clock = pygame.time.Clock()
    font = pygame.font.Font(None, 40)

    screen.fill((255, 255, 255))
    text = font.render("Wait for Green...", True, (0, 0, 0))
    screen.blit(text, (150, 150))
    pygame.display.update()

    wait = random.randint(2000, 5000) / 1000
    time.sleep(wait)
    screen.fill((0, 255, 0))
    pygame.display.update()
    start_time = time.time()

    reacted = False
    while not reacted:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                reaction = time.time() - start_time
                screen.fill((255, 255, 255))
                result = font.render(f"Reaction Time: {reaction:.3f} seconds", True, (0, 0, 0))
                screen.blit(result, (150, 150))
                pygame.display.update()
                time.sleep(2)
                reacted = True