import pygame
import random
import sys
import math

# Initialize pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 600, 600
ROWS, COLS = 10, 10
CELL_SIZE = WIDTH // COLS

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (200, 50, 50)
GREEN = (50, 200, 50)
BLUE = (50, 50, 200)
YELLOW = (240, 240, 200)
BROWN = (150, 100, 50)

# Setup window
screen = pygame.display.set_mode((WIDTH + 200, HEIGHT))
pygame.display.set_caption("Snake and Ladder - 2 Players")

# Fonts
font = pygame.font.SysFont("comicsansms", 24)

# Define snakes and ladders (start:end)
snakes = {98: 79, 95: 75, 93: 73, 87: 24, 64: 60, 62: 19, 54: 34, 17: 7}
ladders = {4: 14, 9: 31, 20: 38, 28: 84, 40: 59, 51: 67, 63: 81, 71: 91}

# Player positions
positions = [1, 1]
turn = 0  # 0 = Player 1, 1 = Player 2

# Draw board
def draw_board():
    screen.fill(WHITE)
    num = 100
    for row in range(ROWS):
        for col in range(COLS):
            x = col * CELL_SIZE
            y = row * CELL_SIZE
            rect = pygame.Rect(x, y, CELL_SIZE, CELL_SIZE)
            pygame.draw.rect(screen, YELLOW if (row + col) % 2 == 0 else WHITE, rect)
            pygame.draw.rect(screen, BLACK, rect, 2)

            # Numbering in zigzag pattern
            if row % 2 == 0:
                val = num - (COLS - col - 1)
            else:
                val = num - col
            text = font.render(str(val), True, BLACK)
            screen.blit(text, (x + 5, y + 5))
        num -= 10

# Convert board position to pixel coordinates
def pos_to_coords(pos):
    row = (pos - 1) // 10
    col = (pos - 1) % 10
    if row % 2 == 1:  # Reverse direction every other row
        col = 9 - col
    x = col * CELL_SIZE + CELL_SIZE // 2
    y = HEIGHT - (row * CELL_SIZE + CELL_SIZE // 2)
    return x, y

# Draw wavy snake between two points
def draw_snake(start, end, color=RED):
    x1, y1 = pos_to_coords(start)
    x2, y2 = pos_to_coords(end)

    points = []``
    steps = 20
    for i in range(steps + 1):
        t = i / steps
        # Linear interpolation
        x = (1 - t) * x1 + t * x2
        y = (1 - t) * y1 + t * y2
        # Add sine wave to make snake wiggly
        offset = 20 * math.sin(t * 4 * math.pi)
        perp_dx = (y2 - y1)
        perp_dy = -(x2 - x1)
        length = math.hypot(perp_dx, perp_dy)
        if length != 0:
            perp_dx /= length
            perp_dy /= length
        x += offset * perp_dx
        y += offset * perp_dy
        points.append((int(x), int(y)))

    # Draw snake body
    pygame.draw.lines(screen, color, False, points, 8)

    # Snake head (circle at start)
    head_x, head_y = points[0]
    pygame.draw.circle(screen, color, (head_x, head_y), 15)
    pygame.draw.circle(screen, WHITE, (head_x - 5, head_y - 5), 4)  # eye
    pygame.draw.circle(screen, WHITE, (head_x + 5, head_y - 5), 4)  # eye
    pygame.draw.line(screen, (255, 0, 0), (head_x, head_y + 10), (head_x, head_y + 20), 3)  # tongue

# Draw ladders
def draw_ladder(start, end):
    x1, y1 = pos_to_coords(start)
    x2, y2 = pos_to_coords(end)
    pygame.draw.line(screen, BROWN, (x1 - 10, y1), (x2 - 10, y2), 6)
    pygame.draw.line(screen, BROWN, (x1 + 10, y1), (x2 + 10, y2), 6)
    for i in range(6):
        t = i / 5
        rung_x = (1 - t) * (x1 - 10) + t * (x2 - 10)
        rung_y = (1 - t) * y1 + t * y2
        pygame.draw.line(screen, BROWN, (rung_x, rung_y), (rung_x + 20, rung_y), 4)

# Draw snakes and ladders
def draw_snakes_ladders():
    for start, end in snakes.items():
        draw_snake(start, end)
    for start, end in ladders.items():
        draw_ladder(start, end)

# Draw players
def draw_players():
    for i, pos in enumerate(positions):
        x, y = pos_to_coords(pos)
        color = BLUE if i == 0 else BLACK
        pygame.draw.circle(screen, color, (x, y), 15)

# Roll dice
def roll_dice():
    return random.randint(1, 6)

# Game loop
clock = pygame.time.Clock()
winner = None

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN and winner is None:
            if event.key == pygame.K_SPACE:
                dice = roll_dice()
                new_pos = positions[turn] + dice
                if new_pos <= 100:
                    positions[turn] = new_pos
                # Check snakes
                if positions[turn] in snakes:
                    positions[turn] = snakes[positions[turn]]
                # Check ladders
                if positions[turn] in ladders:
                    positions[turn] = ladders[positions[turn]]
                # Check winner
                if positions[turn] == 100:
                    winner = turn
                # Change turn
                turn = 1 - turn

    # Draw everything
    draw_board()
    draw_snakes_ladders()
    draw_players()

    # Sidebar info
    pygame.draw.rect(screen, WHITE, (WIDTH, 0, 200, HEIGHT))
    info_text = font.render("Press SPACE", True, BLACK)
    turn_text = font.render(f"Turn: Player {turn+1}", True, BLUE if turn == 0 else BLACK)
    screen.blit(info_text, (WIDTH + 20, 50))
    screen.blit(turn_text, (WIDTH + 20, 100))

    if winner is not None:
        win_text = font.render(f"Player {winner+1} Wins!", True, GREEN)
        screen.blit(win_text, (WIDTH + 20, 200))

    pygame.display.flip()
    clock.tick(30)