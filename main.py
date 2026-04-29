import random
import sys

import pygame


WINDOW_WIDTH = 600
WINDOW_HEIGHT = 400
CELL_SIZE = 20

GRID_WIDTH = WINDOW_WIDTH // CELL_SIZE
GRID_HEIGHT = WINDOW_HEIGHT // CELL_SIZE

FPS = 10

BLACK = (30, 30, 30)
WHITE = (245, 245, 245)
GREEN = (50, 205, 50)
DARK_GREEN = (34, 139, 34)
RED = (220, 20, 60)


def random_food_position(snake):
    """Generate a food position that is not inside the snake."""
    while True:
        position = (
            random.randint(0, GRID_WIDTH - 1),
            random.randint(0, GRID_HEIGHT - 1),
        )
        if position not in snake:
            return position


def draw_text(surface, text, font, color, x, y, center=False):
    """Draw text on the screen."""
    text_surface = font.render(text, True, color)
    text_rect = text_surface.get_rect()

    if center:
        text_rect.center = (x, y)
    else:
        text_rect.topleft = (x, y)

    surface.blit(text_surface, text_rect)


def reset_game():
    """Create the initial game state."""
    snake = [(10, 10), (9, 10), (8, 10)]
    direction = (1, 0)
    food = random_food_position(snake)
    score = 0
    game_over = False
    return snake, direction, food, score, game_over


def change_direction(current_direction, new_direction):
    """Prevent the snake from moving directly backwards."""
    if current_direction[0] + new_direction[0] == 0 and current_direction[1] + new_direction[1] == 0:
        return current_direction
    return new_direction


def draw_game(screen, snake, food, score, font):
    screen.fill(BLACK)

    for segment in snake:
        rect = pygame.Rect(
            segment[0] * CELL_SIZE,
            segment[1] * CELL_SIZE,
            CELL_SIZE,
            CELL_SIZE,
        )
        pygame.draw.rect(screen, GREEN, rect)
        pygame.draw.rect(screen, DARK_GREEN, rect, 1)

    food_rect = pygame.Rect(
        food[0] * CELL_SIZE,
        food[1] * CELL_SIZE,
        CELL_SIZE,
        CELL_SIZE,
    )
    pygame.draw.rect(screen, RED, food_rect)

    draw_text(screen, f"Score: {score}", font, WHITE, 10, 10)
    pygame.display.flip()


def draw_game_over(screen, score, title_font, info_font):
    screen.fill(BLACK)
    draw_text(screen, "Game Over", title_font, WHITE, WINDOW_WIDTH // 2, 130, center=True)
    draw_text(screen, f"Final Score: {score}", info_font, WHITE, WINDOW_WIDTH // 2, 190, center=True)
    draw_text(screen, "Press R to Restart", info_font, WHITE, WINDOW_WIDTH // 2, 230, center=True)
    draw_text(screen, "Press ESC to Exit", info_font, WHITE, WINDOW_WIDTH // 2, 265, center=True)
    pygame.display.flip()


def main():
    pygame.init()
    pygame.display.set_caption("Simple Snake")

    screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    clock = pygame.time.Clock()

    font = pygame.font.SysFont(None, 32)
    title_font = pygame.font.SysFont(None, 52)

    snake, direction, food, score, game_over = reset_game()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if not game_over:
                    if event.key == pygame.K_UP:
                        direction = change_direction(direction, (0, -1))
                    elif event.key == pygame.K_DOWN:
                        direction = change_direction(direction, (0, 1))
                    elif event.key == pygame.K_LEFT:
                        direction = change_direction(direction, (-1, 0))
                    elif event.key == pygame.K_RIGHT:
                        direction = change_direction(direction, (1, 0))
                else:
                    if event.key == pygame.K_r:
                        snake, direction, food, score, game_over = reset_game()
                    elif event.key == pygame.K_ESCAPE:
                        pygame.quit()
                        sys.exit()

        if not game_over:
            head_x, head_y = snake[0]
            move_x, move_y = direction
            new_head = (head_x + move_x, head_y + move_y)

            hit_wall = (
                new_head[0] < 0
                or new_head[0] >= GRID_WIDTH
                or new_head[1] < 0
                or new_head[1] >= GRID_HEIGHT
            )
            hit_self = new_head in snake

            if hit_wall or hit_self:
                game_over = True
            else:
                snake.insert(0, new_head)

                if new_head == food:
                    score += 1
                    food = random_food_position(snake)
                else:
                    snake.pop()

            draw_game(screen, snake, food, score, font)
        else:
            draw_game_over(screen, score, title_font, font)

        clock.tick(FPS)


if __name__ == "__main__":
    main()
