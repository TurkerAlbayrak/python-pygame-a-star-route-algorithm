import pygame
import heapq
import random

# =========================
# SETUP
# =========================
WIDTH, HEIGHT = 800, 800
GRID_SIZE = 20

ROWS = HEIGHT // GRID_SIZE
COLS = WIDTH // GRID_SIZE

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

# =========================
# COLORS
# =========================
WHITE = (240,240,240)
BLACK = (20,20,20)
RED = (220,60,60)
GREEN = (60,220,120)
BLUE = (80,160,255)
GRAY = (120,120,120)
YELLOW = (240,220,80)

# =========================
# GRID
# =========================
grid = [[0 for _ in range(COLS)] for _ in range(ROWS)]

start = None
end = None
path = []

# =========================
# NODE HELPERS
# =========================
def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def neighbors(node):
    x, y = node
    for dx, dy in [(1,0),(-1,0),(0,1),(0,-1)]:
        nx, ny = x + dx, y + dy
        if 0 <= nx < COLS and 0 <= ny < ROWS:
            if grid[ny][nx] == 0:
                yield (nx, ny)

# =========================
# A* ALGORITHM
# =========================
def astar(start, end):
    open_set = []
    heapq.heappush(open_set, (0, start))

    came_from = {}
    g_score = {start: 0}

    while open_set:
        _, current = heapq.heappop(open_set)

        if current == end:
            # reconstruct path
            path = []
            while current in came_from:
                path.append(current)
                current = came_from[current]
            path.reverse()
            return path

        for n in neighbors(current):
            temp_g = g_score[current] + 1

            if n not in g_score or temp_g < g_score[n]:
                g_score[n] = temp_g
                f = temp_g + heuristic(n, end)
                heapq.heappush(open_set, (f, n))
                came_from[n] = current

    return []

# =========================
# DRAW
# =========================
def draw():
    screen.fill(WHITE)

    for y in range(ROWS):
        for x in range(COLS):
            rect = pygame.Rect(x*GRID_SIZE, y*GRID_SIZE, GRID_SIZE, GRID_SIZE)

            if grid[y][x] == 1:
                pygame.draw.rect(screen, BLACK, rect)
            pygame.draw.rect(screen, GRAY, rect, 1)

    if start:
        pygame.draw.rect(screen, GREEN, (start[0]*GRID_SIZE, start[1]*GRID_SIZE, GRID_SIZE, GRID_SIZE))

    if end:
        pygame.draw.rect(screen, RED, (end[0]*GRID_SIZE, end[1]*GRID_SIZE, GRID_SIZE, GRID_SIZE))

    for p in path:
        pygame.draw.rect(screen, BLUE, (p[0]*GRID_SIZE, p[1]*GRID_SIZE, GRID_SIZE, GRID_SIZE))

# =========================
# MAIN LOOP
# =========================
running = True
while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # mouse
        if event.type == pygame.MOUSEBUTTONDOWN:
            x, y = pygame.mouse.get_pos()
            gx, gy = x // GRID_SIZE, y // GRID_SIZE

            if event.button == 1:
                start = (gx, gy)
            if event.button == 3:
                end = (gx, gy)

        # generate obstacles
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                for _ in range(300):
                    x = random.randint(0, COLS-1)
                    y = random.randint(0, ROWS-1)
                    grid[y][x] = 1

            if event.key == pygame.K_RETURN:
                if start and end:
                    path = astar(start, end)

            if event.key == pygame.K_c:
                grid = [[0 for _ in range(COLS)] for _ in range(ROWS)]
                path = []

    draw()
    pygame.display.flip()

pygame.quit()