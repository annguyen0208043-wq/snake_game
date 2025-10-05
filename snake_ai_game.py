import pygame
import sys
import random
from collections import deque

# --- Cấu hình ---
WIDTH, HEIGHT = 600, 600
ROWS, COLS = 20, 20
CELL_SIZE = WIDTH // COLS

# --- Màu sắc ---
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED   = (255, 0, 0)
WHITE = (255, 255, 255)
BLUE  = (0, 0, 255)

pygame.init()
win = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake AI with Pathfinding")

# --- Khởi tạo rắn và thức ăn ---
snake = [(5, 5)]
food = (random.randint(0, COLS-1), random.randint(0, ROWS-1))

# Đảm bảo thức ăn không spawn trên rắn
while food in snake:
    food = (random.randint(0, COLS-1), random.randint(0, ROWS-1))

clock = pygame.time.Clock()

def draw():
    """Vẽ game"""
    win.fill(BLACK)

    # Vẽ grid (tùy chọn)
    for x in range(0, WIDTH, CELL_SIZE):
        pygame.draw.line(win, (40, 40, 40), (x, 0), (x, HEIGHT))
    for y in range(0, HEIGHT, CELL_SIZE):
        pygame.draw.line(win, (40, 40, 40), (0, y), (WIDTH, y))

    # Vẽ rắn
    for i, (x, y) in enumerate(snake):
        color = GREEN if i == 0 else (0, 200, 0)  # Đầu rắn sáng hơn
        pygame.draw.rect(win, color, (x*CELL_SIZE, y*CELL_SIZE, CELL_SIZE, CELL_SIZE))
        pygame.draw.rect(win, WHITE, (x*CELL_SIZE, y*CELL_SIZE, CELL_SIZE, CELL_SIZE), 1)

    # Vẽ thức ăn
    fx, fy = food
    pygame.draw.rect(win, RED, (fx*CELL_SIZE, fy*CELL_SIZE, CELL_SIZE, CELL_SIZE))
    pygame.draw.rect(win, WHITE, (fx*CELL_SIZE, fy*CELL_SIZE, CELL_SIZE, CELL_SIZE), 1)

    pygame.display.update()

def bfs(start, goal, snake_body):
    """
    Thuật toán BFS (Breadth-First Search) tìm đường ngắn nhất
    start: vị trí bắt đầu (x, y)
    goal: vị trí đích (x, y)
    snake_body: danh sách các vị trí thân rắn để tránh
    """
    queue = deque([start])
    visited = {start: None}  # node -> parent

    while queue:
        current = queue.popleft()
        if current == goal:
            break
        
        x, y = current
        # Kiểm tra 4 hướng: phải, trái, xuống, lên
        for dx, dy in [(1,0), (-1,0), (0,1), (0,-1)]:
            nx, ny = x + dx, y + dy
            
            # Kiểm tra biên giới
            if 0 <= nx < COLS and 0 <= ny < ROWS:
                # Kiểm tra ô chưa thăm và không phải thân rắn
                if (nx, ny) not in visited and (nx, ny) not in snake_body:
                    queue.append((nx, ny))
                    visited[(nx, ny)] = current

    # Truy vết đường đi từ goal về start
    path = []
    if goal in visited:
        node = goal
        while node != start:
            path.append(node)
            node = visited[node]
        path.reverse()
    
    return path

def generate_new_food():
    """Tạo thức ăn mới không trùng với thân rắn"""
    while True:
        new_food = (random.randint(0, COLS-1), random.randint(0, ROWS-1))
        if new_food not in snake:
            return new_food

def main():
    """Hàm chính chạy game"""
    global snake, food
    
    running = True
    score = 0
    
    print("🐍 Snake AI Game với thuật toán BFS")
    print("📍 Rắn sẽ tự động tìm đường đến thức ăn")
    print("❌ Đóng cửa sổ để thoát")
    
    while running:
        clock.tick(10)  # Tốc độ game (10 FPS)

        # Xử lý sự kiện
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # Lấy vị trí đầu rắn
        head = snake[0]
        
        # Tìm đường đi bằng BFS
        path = bfs(head, food, snake[1:])  # Loại bỏ đầu rắn khỏi obstacle

        if path:  # Nếu có đường đi
            new_head = path[0]  # Bước tiếp theo
            snake.insert(0, new_head)
            
            # Kiểm tra ăn mồi
            if new_head == food:
                score += 1
                print(f"🍎 Điểm: {score}")
                food = generate_new_food()
            else:
                snake.pop()  # Xóa đuôi rắn
                
            # Kiểm tra va chạm với chính mình (an toàn hơn)
            if new_head in snake[1:]:
                print(f"💀 Game Over! Rắn cắn vào chính mình. Điểm cuối: {score}")
                running = False
                
        else:  # Không có đường đi
            print(f"🚫 Không tìm được đường đi! Game Over. Điểm cuối: {score}")
            running = False

        # Vẽ game
        draw()

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()