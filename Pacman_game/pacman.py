
import pygame
import math

pygame.init()

# Window
WIDTH, HEIGHT = 800, 600
TILE = 40
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pac-Man Arcade")

# Colors
BLACK = (5, 5, 20)
BLUE = (30, 70, 255)
YELLOW = (255, 230, 0)
WHITE = (255, 255, 255)
RED = (255, 50, 70)
PINK = (255, 100, 200)
CYAN = (0, 230, 255)

font = pygame.font.Font(None, 34)
big_font = pygame.font.Font(None, 64)
clock = pygame.time.Clock()

# 1 = wall, 0 = path
maze = [
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
    [1,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,1],
    [1,0,1,1,0,1,1,0,0,1,0,1,1,0,1,1,0,0,0,1],
    [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
    [1,0,1,0,1,1,1,0,1,1,1,0,1,1,1,0,1,0,0,1],
    [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
    [1,0,1,1,0,1,0,1,1,0,1,1,0,1,1,0,1,0,0,1],
    [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
    [1,0,1,0,1,0,1,0,1,0,1,0,1,0,1,0,1,0,0,1],
    [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
]

def create_dots():
    result = set()
    for r, row in enumerate(maze):
        for c, cell in enumerate(row):
            if cell == 0:
                result.add((c * TILE + 20, r * TILE + 20))
    result.discard((60, 60))
    return result

def is_wall(x, y):
    col = int(x // TILE)
    row = int(y // TILE)

    if row < 0 or row >= len(maze):
        return True
    if col < 0 or col >= len(maze[0]):
        return True

    return maze[row][col] == 1

def reset_game():
    return {
        "px": 60,
        "py": 60,
        "ghosts": [
            [700, 380, RED],
            [580, 300, PINK],
            [700, 180, CYAN]
        ],
        "dots": create_dots(),
        "score": 0,
        "state": "playing",
        "direction": "right"
    }

game = reset_game()
state = "menu"
frame = 0
running = True

while running:
    clock.tick(60)
    frame += 1

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if state == "menu" and event.key == pygame.K_RETURN:
                game = reset_game()
                state = "playing"

            elif state in ("win", "over") and event.key == pygame.K_r:
                game = reset_game()
                state = "playing"

            elif event.key == pygame.K_ESCAPE:
                running = False

    screen.fill(BLACK)

    if state == "menu":
        title = big_font.render("PAC-MAN", True, YELLOW)
        start = font.render("Press ENTER to Start", True, WHITE)
        info = font.render("Arrow Keys: Move", True, CYAN)

        screen.blit(title, title.get_rect(center=(WIDTH//2, 220)))
        screen.blit(start, start.get_rect(center=(WIDTH//2, 320)))
        screen.blit(info, info.get_rect(center=(WIDTH//2, 370)))

    elif state == "playing":
        keys = pygame.key.get_pressed()
        px, py = game["px"], game["py"]
        speed = 3

        nx, ny = px, py

        if keys[pygame.K_LEFT]:
            nx -= speed
            game["direction"] = "left"
        elif keys[pygame.K_RIGHT]:
            nx += speed
            game["direction"] = "right"
        elif keys[pygame.K_UP]:
            ny -= speed
            game["direction"] = "up"
        elif keys[pygame.K_DOWN]:
            ny += speed
            game["direction"] = "down"

        # Check wall collision using the player's radius
        radius = 13
        if not (
            is_wall(nx - radius, ny - radius)
            or is_wall(nx + radius, ny - radius)
            or is_wall(nx - radius, ny + radius)
            or is_wall(nx + radius, ny + radius)
        ):
            px, py = nx, ny

        game["px"], game["py"] = px, py

        # Collect dots
        for dot in list(game["dots"]):
            if math.hypot(px - dot[0], py - dot[1]) < 17:
                game["dots"].remove(dot)
                game["score"] += 10

        # Move ghosts toward player, avoiding walls
        for ghost in game["ghosts"]:
            gx, gy, color = ghost
            dx, dy = px - gx, py - gy

            if abs(dx) >= abs(dy):
                candidates = [
                    (gx + (2 if dx > 0 else -2), gy),
                    (gx, gy + (2 if dy > 0 else -2))
                ]
            else:
                candidates = [
                    (gx, gy + (2 if dy > 0 else -2)),
                    (gx + (2 if dx > 0 else -2), gy)
                ]

            for tx, ty in candidates:
                if not (
                    is_wall(tx - 12, ty - 12)
                    or is_wall(tx + 12, ty + 12)
                ):
                    gx, gy = tx, ty
                    break

            ghost[0], ghost[1] = gx, gy

            if math.hypot(px - gx, py - gy) < 24:
                state = "over"

        if not game["dots"] and state == "playing":
            state = "win"

        # Draw maze
        for r, row in enumerate(maze):
            for c, cell in enumerate(row):
                if cell == 1:
                    pygame.draw.rect(
                        screen, BLUE,
                        (c*TILE, r*TILE, TILE, TILE),
                        border_radius=5
                    )

        # Draw dots
        for dx, dy in game["dots"]:
            pygame.draw.circle(screen, WHITE, (dx, dy), 4)

        # Animated Pac-Man mouth
        px, py = int(game["px"]), int(game["py"])
        mouth = abs(math.sin(frame * 0.15)) * 0.65

        angles = {
            "right": 0,
            "down": math.pi / 2,
            "left": math.pi,
            "up": -math.pi / 2
        }

        angle = angles[game["direction"]]
        pygame.draw.circle(screen, YELLOW, (px, py), 14)

        if mouth > 0.05:
            a1 = angle - mouth
            a2 = angle + mouth
            p1 = (px + int(17 * math.cos(a1)),
                  py + int(17 * math.sin(a1)))
            p2 = (px + int(17 * math.cos(a2)),
                  py + int(17 * math.sin(a2)))
            pygame.draw.polygon(screen, BLACK, [(px, py), p1, p2])

        # Draw ghosts
        for gx, gy, color in game["ghosts"]:
            gx, gy = int(gx), int(gy)
            pygame.draw.circle(screen, color, (gx, gy), 13)
            pygame.draw.rect(screen, color, (gx-13, gy, 26, 12))
            pygame.draw.circle(screen, WHITE, (gx-5, gy-2), 4)
            pygame.draw.circle(screen, WHITE, (gx+5, gy-2), 4)
            pygame.draw.circle(screen, BLACK, (gx-4, gy-2), 2)
            pygame.draw.circle(screen, BLACK, (gx+6, gy-2), 2)

        screen.blit(
            font.render(f"Score: {game['score']}", True, WHITE),
            (10, 10)
        )

    elif state in ("win", "over"):
        message = "YOU WIN!" if state == "win" else "GAME OVER"
        color = YELLOW if state == "win" else RED

        title = big_font.render(message, True, color)
        score = font.render(
            f"Final Score: {game['score']}", True, WHITE
        )
        restart = font.render("Press R to Restart", True, CYAN)

        screen.blit(title, title.get_rect(center=(WIDTH//2, 230)))
        screen.blit(score, score.get_rect(center=(WIDTH//2, 300)))
        screen.blit(restart, restart.get_rect(center=(WIDTH//2, 360)))

    pygame.display.flip()

pygame.quit()
