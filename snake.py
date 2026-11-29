
import pygame
import random
import sys
import math

pygame.init()

WIDTH, HEIGHT = 700, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake 🐍")

CELL_SIZE = 22
COLS, ROWS = 20, 15

GRID_W = COLS * CELL_SIZE
GRID_H = ROWS * CELL_SIZE

OFFSET_X = (WIDTH - GRID_W) // 2
OFFSET_Y = (HEIGHT - GRID_H) // 2

# colores
BG = (4, 10, 36)             
#CELL_LIGHT = (170, 215, 81)   |
#CELL_DARK = (162, 209, 73)    | verde
#BORDER = (90, 140, 50)        |
WHITE = (255, 255, 255)
    # rosa
CELL_LIGHT = (255, 185, 200)
CELL_DARK = (255, 170, 190)
BORDER = (145, 9, 45)

font = pygame.font.SysFont(None, 40)
big_font = pygame.font.SysFont(None, 70)

def rainbow(i, t):
    return (
        int(math.sin(i * 0.3 + t) * 127 + 128),
        int(math.sin(i * 0.3 + t + 2) * 127 + 128),
        int(math.sin(i * 0.3 + t + 4) * 127 + 128)
    )

def darker(c, f=0.6):
    return (int(c[0]*f), int(c[1]*f), int(c[2]*f))

def spawn_food(snake):
    while True:
        pos = (random.randrange(COLS), random.randrange(ROWS))
        if pos not in snake:
            return pos

def reset():
    snake = [(COLS//2, ROWS//2)]
    return snake, snake.copy(), (1,0), spawn_food(snake), 0, pygame.time.get_ticks()

snake, prev_snake, direction, food, score, start_time = reset()

clock = pygame.time.Clock()

move_delay = 140
timer_accum = 0

game_state = "start"   # start / playing / end
result_text = ""
end_time = 0

# animación
popup_scale = 0

def to_pixel(pos):
    return (
        OFFSET_X + pos[0] * CELL_SIZE,
        OFFSET_Y + pos[1] * CELL_SIZE
    )

while True:
    dt = clock.tick(60)
    timer_accum += dt

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        elif event.type == pygame.KEYDOWN:
            if game_state == "start":
                snake, prev_snake, direction, food, score, start_time = reset()
                game_state = "playing"

            elif game_state == "end":
                game_state = "start"

            elif game_state == "playing":
                if event.key == pygame.K_UP and direction != (0,1):
                    direction = (0,-1)
                elif event.key == pygame.K_DOWN and direction != (0,-1):
                    direction = (0,1)
                elif event.key == pygame.K_LEFT and direction != (1,0):
                    direction = (-1,0)
                elif event.key == pygame.K_RIGHT and direction != (-1,0):
                    direction = (1,0)

    if game_state == "playing" and timer_accum >= move_delay:
        timer_accum = 0
        prev_snake = snake.copy()

        new_head = (snake[0][0] + direction[0],
                    snake[0][1] + direction[1])

        # perder
        if (new_head[0] < 0 or new_head[0] >= COLS or
            new_head[1] < 0 or new_head[1] >= ROWS or
            new_head in snake):
            
            game_state = "end"
            result_text = "Game Over"
            end_time = (pygame.time.get_ticks() - start_time)//1000
            popup_scale = 0
            continue

        snake.insert(0, new_head)

        if new_head == food:
            score += 1
            food = spawn_food(snake)
        else:
            snake.pop()

        # ganar
        if len(snake) == COLS * ROWS:
            game_state = "end"
            result_text = "You Win"
            end_time = (pygame.time.get_ticks() - start_time)//1000
            popup_scale = 0

    interp = timer_accum / move_delay

    screen.fill(BG)

    # tablero
    for x in range(COLS):
        for y in range(ROWS):
            rect = pygame.Rect(OFFSET_X + x * CELL_SIZE, OFFSET_Y + y * CELL_SIZE, CELL_SIZE, CELL_SIZE)
            
            color = CELL_LIGHT if (x + y) % 2 == 0 else CELL_DARK
            pygame.draw.rect(screen, color, rect)

    pygame.draw.rect(screen, BORDER, (OFFSET_X-4, OFFSET_Y-4, GRID_W+8, GRID_H+8), width=4, border_radius=12)

    # comida
    fx, fy = to_pixel(food)
    pygame.draw.circle(screen, (220, 60, 60), (fx + CELL_SIZE//2, fy + CELL_SIZE//2), 6)

    # snake
    for i in range(len(snake)):
        curr = snake[i]
        prev = prev_snake[i] if i < len(prev_snake) else curr

        cx, cy = to_pixel(curr)
        px, py = to_pixel(prev)

        x = px + (cx - px) * interp
        y = py + (cy - py) * interp

        color = rainbow(i, pygame.time.get_ticks()/200)
        border_color = darker(color)

        center = (int(x + CELL_SIZE//2), int(y + CELL_SIZE//2))
        pygame.draw.circle(screen, border_color, center, 9)
        pygame.draw.circle(screen, color, center, 7)

    # UI
    if game_state == "playing":
        elapsed = (pygame.time.get_ticks() - start_time)//1000
    else:
        elapsed = end_time

    timer_text = font.render(f"{elapsed}s", True, WHITE)
    screen.blit(timer_text, (OFFSET_X, OFFSET_Y - 40))

    score_text = font.render(f"{score}", True, WHITE)
    score_rect = score_text.get_rect(topright=(OFFSET_X + GRID_W, OFFSET_Y - 40))
    screen.blit(score_text, score_rect)

    # pantalla inicial
    if game_state == "start":
        text = font.render("Press any key to start", True, WHITE)
        rect = text.get_rect(center=(WIDTH//2, HEIGHT//2))
        screen.blit(text, rect)

    # pantalla final 
    if game_state == "end":
        popup_scale += dt * 0.005
        popup_scale = min(popup_scale, 1)

        w, h = 300 * popup_scale, 200 * popup_scale
        popup = pygame.Rect(
            WIDTH//2 - w//2,
            HEIGHT//2 - h//2,
            w, h
        )

        pygame.draw.rect(screen, (145, 9, 45), popup, border_radius=12)
        pygame.draw.rect(screen, WHITE, popup, 3, border_radius=12)

        if popup_scale > 0.9:
            title = big_font.render(result_text, True, WHITE)
            t_rect = title.get_rect(center=(WIDTH//2, HEIGHT//2 - 40))
            screen.blit(title, t_rect)

            stats = font.render(f"{end_time}s  |  {score}", True, WHITE)
            s_rect = stats.get_rect(center=(WIDTH//2, HEIGHT//2 + 20))
            screen.blit(stats, s_rect)

            hint = font.render("press any key", True, WHITE)
            h_rect = hint.get_rect(center=(WIDTH//2, HEIGHT//2 + 70))
            screen.blit(hint, h_rect)

    pygame.display.update()