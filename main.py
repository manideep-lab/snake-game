
import pygame
import random
import sys

# Initialize Pygame
pygame.init()

# Screen settings
WIDTH = 600
HEIGHT = 400
CELL_SIZE = 20

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

clock = pygame.time.Clock()

# Colors
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
WHITE = (255, 255, 255)

font = pygame.font.SysFont(None, 30)

# Create snake
def reset_game():
    snake = [(100, 100), (80, 100), (60, 100)]
    direction = (CELL_SIZE, 0)
    score = 0
    food = create_food(snake)
    return snake, direction, score, food

# Generate food
def create_food(snake):
    available = [
        (x, y)
        for x in range(0, WIDTH, CELL_SIZE)
        for y in range(0, HEIGHT, CELL_SIZE)
        if (x, y) not in snake
    ]

    if not available:
        return None

    return random.choice(available)

snake, direction, score, food = reset_game()

game_over = False
running = True

# Main game loop
while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_UP and direction != (0, CELL_SIZE):
                direction = (0, -CELL_SIZE)

            elif event.key == pygame.K_DOWN and direction != (0, -CELL_SIZE):
                direction = (0, CELL_SIZE)

            elif event.key == pygame.K_LEFT and direction != (CELL_SIZE, 0):
                direction = (-CELL_SIZE, 0)

            elif event.key == pygame.K_RIGHT and direction != (-CELL_SIZE, 0):
                direction = (CELL_SIZE, 0)

            elif event.key == pygame.K_r and game_over:
                snake, direction, score, food = reset_game()
                game_over = False

    if not game_over:

        # Move snake
        new_head = (
            snake[0][0] + direction[0],
            snake[0][1] + direction[1]
        )

        # Check wall collision
        if (new_head[0] < 0 or new_head[0] >= WIDTH or
                new_head[1] < 0 or new_head[1] >= HEIGHT):

            game_over = True

        else:
            eating = new_head == food

            # Check self collision
            body = snake if eating else snake[:-1]

            if new_head in body:
                game_over = True

            else:
                snake.insert(0, new_head)

                if eating:
                    score += 10
                    food = create_food(snake)

                    if food is None:
                        game_over = True
                else:
                    snake.pop()

    # Draw screen
    screen.fill(BLACK)

    for part in snake:
        pygame.draw.rect(
            screen, GREEN,
            (part[0], part[1], CELL_SIZE, CELL_SIZE)
        )

    if food is not None:
        pygame.draw.rect(
            screen, RED,
            (food[0], food[1], CELL_SIZE, CELL_SIZE)
        )

    # Display score
    score_text = font.render(
        "Score: " + str(score), True, WHITE
    )
    screen.blit(score_text, (10, 10))

    if game_over:
        message = font.render(
            "GAME OVER! Press R to Restart", True, WHITE
        )
        screen.blit(message, (90, HEIGHT // 2))

    pygame.display.update()
    clock.tick(10)

pygame.quit()
sys.exit()
