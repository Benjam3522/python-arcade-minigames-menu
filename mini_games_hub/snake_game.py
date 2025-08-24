import pygame, random

def main():
    pygame.init()
    WIDTH, HEIGHT = 600, 400
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    clock = pygame.time.Clock()
    font = pygame.font.SysFont(None, 60)

    snake = [(100,200)]
    direction = (20,0)
    food = (200, 200)
    running = True
    score = 0

    while running:
        screen.fill((255, 255, 255))
        for x,y in snake:
            pygame.draw.rect(screen, (0, 255, 0), (x, y, 20, 20))
        pygame.draw.rect(screen, (255, 0, 0), (*food, 20, 20))
        text = font.render(f"Score: {score}", True, (0, 0, 0))
        screen.blit(text, (10, 10))
        pygame.display.update()
        clock.tick(10)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP and direction != (0,20):
                    direction = (0,-20)
                elif event.key == pygame.K_DOWN and direction != (0,-20):
                    direction = (0,20)
                elif event.key == pygame.K_LEFT and direction != (20,0):
                    direction = (-20,0)
                elif event.key == pygame.K_RIGHT and direction != (-20,0):
                    direction = (20,0)

        new_head = (snake[0][0] + direction[0], snake[0][1] + direction[1])
        snake.insert(0, new_head)

        if new_head == food:
            score += 1
            food = (random.randint(0, (WIDTH-20)//20)*20, random.randint(0, (HEIGHT-20)//20)*20)
        else:
            snake.pop()

        if (new_head[0] < 0 or new_head[0] >= WIDTH or
            new_head[1] < 0 or new_head[1] >= HEIGHT or
            new_head in snake):
            print(f"Game Over! Final Score: {score}")
            running = False

        