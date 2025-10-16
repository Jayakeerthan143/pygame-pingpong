import pygame
from game.game_engine import GameEngine

pygame.mixer.pre_init(44100, -16, 2, 512)
pygame.init()

WIDTH, HEIGHT = 800, 600
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Ping Pong - Pygame Version")

BLACK = (0, 0, 0)

clock = pygame.time.Clock()
FPS = 60

engine = GameEngine(WIDTH, HEIGHT)


def main():
    running = True
    game_over = False

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        if not game_over:
            engine.handle_input()
            engine.update()
            engine.render(SCREEN)

            pygame.display.flip()

            # ✅ Check for game over — stop gameplay if winner found
            if engine.check_game_over(SCREEN):
                game_over = True

        else:
            # ✅ Wait a bit and then quit game
            pygame.time.delay(2000)
            running = False

        clock.tick(FPS)

    pygame.quit()


if __name__ == "__main__":
    main()
