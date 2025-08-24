import pygame
import dodge_blocks, click_targets, snake_game, reaction_test, memory_game

pygame.init()
WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Mini Games Hub")
font = pygame.font.SysFont(None, 40)

games = [
    "1. Dodge the Blocks",
    "2. Click the Targets",
    "3. Snake Game",
    "4. Reaction Test",
    "5. Memory Game"
]

def main():
    running = True
    while running:
        screen.fill((200, 200, 200))
        title = font.render("Mini Games Hub", True, (0, 0, 0))
        screen.blit(title, (200, 30))

        for i, game in enumerate(games):
            text = font.render(game, True, (0, 0, 0))
            screen.blit(text, (200, 100 + i * 50))

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1:
                    dodge_blocks.main()
                elif event.key == pygame.K_2:
                    click_targets.main()
                elif event.key == pygame.K_3:
                    snake_game.main()
                elif event.key == pygame.K_4:
                    reaction_test.main()
                elif event.key == pygame.K_5:
                    memory_game.main()

    pygame.quit()

if __name__ == "__main__":
    main()
