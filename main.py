import pygame
import random

pygame.init()

# Screen settings
WIDTH = 600
HEIGHT = 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

# Colors
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
WHITE = (255, 255, 255)

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 35)

# Initialize game
def reset_game():
    global snake, direction, food, score, game_over

    snake = [[100, 100]]
    direction = "RIGHT"
    food = [
        random.randrange(0, WIDTH, 20),
        random.randrange(0, HEIGHT, 20)
    ]
    score = 0
    game_over = False

reset_game()

running = True

while running:

    # Handle keyboard and window events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:
                running = False

            if game_over and event.key == pygame.K_r:
                reset_game()

            if not game_over:

                if event.key == pygame.K_UP and direction != "DOWN":
                    direction = "UP"

                elif event.key == pygame.K_DOWN and direction != "UP":
                    direction = "DOWN"

                elif event.key == pygame.K_LEFT and direction != "RIGHT":
                    direction = "LEFT"

                elif event.key == pygame.K_RIGHT and direction != "LEFT":
                    direction = "RIGHT"

    if not game_over:

        # Move snake
        head = snake[0].copy()

        if direction == "UP":
            head[1] -= 20
        elif direction == "DOWN":
            head[1] += 20
        elif direction == "LEFT":
            head[0] -= 20
        elif direction == "RIGHT":
            head[0] += 20

        snake.insert(0, head)

        # Check food collision
        if head == food:
            score += 1

            while True:
                food = [
                    random.randrange(0, WIDTH, 20),
                    random.randrange(0, HEIGHT, 20)
                ]
                if food not in snake:
                    break
        else:
            snake.pop()

        # Check wall collision
        if (head[0] < 0 or head[0] >= WIDTH or
                head[1] < 0 or head[1] >= HEIGHT):
            game_over = True

        # Check self collision
        if head in snake[1:]:
            game_over = True

    # Draw background
    screen.fill(BLACK)

    # Draw snake
    for part in snake:
        pygame.draw.rect(
            screen, GREEN,
            (part[0], part[1], 20, 20)
        )

    # Draw food
    pygame.draw.rect(
        screen, RED,
        (food[0], food[1], 20, 20)
    )

    # Display score
    score_text = font.render(
        "Score: " + str(score), True, WHITE
    )
    screen.blit(score_text, (10, 10))

    # Game Over screen
    if game_over:

        over_text = font.render(
            "GAME OVER!", True, RED
        )
        restart_text = font.render(
            "Press R to Restart", True, WHITE
        )
        exit_text = font.render(
            "Press ESC to Exit", True, WHITE
        )

        screen.blit(over_text, (220, 140))
        screen.blit(restart_text, (185, 190))
        screen.blit(exit_text, (195, 230))

    pygame.display.update()
    clock.tick(10)

pygame.quit()
