import pygame, random, time

def main():
    pygame.init()
    WIDTH, HEIGHT = 600, 400
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    clock = pygame.time.Clock()
    font = pygame.font.Font(None, 60)

    # Game variables
    colors = [(255, 0, 0), (0, 255, 0), (0, 0, 255), (255, 255, 0)]
    rects = [pygame.Rect(50, 50, 100, 100), pygame.Rect(350, 50, 100, 100), pygame.Rect(350, 200, 200, 150), pygame.Rect(350, 200, 200, 150)]
    sequence = []
    user_input = []
    round_num = 1
    running = True

    while running:
        sequence.append(random.randint(0,3))
        user_input = []

        for i in sequence:
            screen.fill((0,0,0))
            for j,rect in enumerate(rects):
                pygame.draw.rect(screen, colors[j], rect)
            pygame.display.update()
            time.sleep(0.5)
            screen.fill((0,0,0))
            for j,rect in enumerate(rects):
                c=(100,100,100) if j!=i else colors[j]
                pygame.draw.rect(screen, c, rect)
            pygame.display.update()
            time.sleep(0.5)
    
    for _ in sequence:
        clicked = None
        while clicked is None:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    running = False
                    return
                if event.type == pygame.MOUSEBUTTONDOWN:
                    for j,rect in enumerate(rects):
                        if rect.collidepoint(event.pos):
                            clicked = j
            clock.tick(30)
        user_input.append(clicked)

    if user_input != sequence:
        screen.fill((255,255,255))
        msg = font.render(f"Game Over! Score: {round_num-1}", True, (0,0,0))
        screen.blit(msg, (150,150))
        pygame.display.update()
        time.sleep(2)
        running = False
    else:
        round_num += 1
