import pygame
import sys
import random
import heapq
from collections import deque
import threading
import time

# --- Cấu hình ---
WINDOW_WIDTH, WINDOW_HEIGHT = 1200, 600
MAP_WIDTH, MAP_HEIGHT = 600, 600
ROWS, COLS = 20, 20
CELL_SIZE = MAP_WIDTH // COLS

# --- Màu sắc ---
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
GRAY = (128, 128, 128)
DARK_GRAY = (64, 64, 64)

pygame.init()
win = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("Snake AI - Dual Arena Comparison")


try:
    font = pygame.font.SysFont('arial', 20)
    big_font = pygame.font.SysFont('arial', 32, bold=True)
except:
    font = pygame.font.Font(None, 24)
    big_font = pygame.font.Font(None, 36)

class SnakeGame:
    def __init__(self, start_pos, algorithm_name, color, x_offset=0):
        self.snake = [start_pos]
        self.algorithm = algorithm_name
        self.color = color
        self.x_offset = x_offset  # Offset để vẽ bản đồ thứ 2
        self.score = 0
        self.steps = 0
        self.path = []
        self.visited_cells = set()
        self.food = self.generate_food()
        self.game_over = False
        
    def generate_food(self):
        while True:
            food = (random.randint(0, COLS-1), random.randint(0, ROWS-1))
            if food not in self.snake:
                return food
    
    def manhattan_distance(self, pos1, pos2):
        return abs(pos1[0] - pos2[0]) + abs(pos1[1] - pos2[1])
    
    def bfs(self, start, goal):
        if start == goal:
            return []
            
        queue = deque([start])
        visited = {start: None}

        while queue:
            current = queue.popleft()
            if current == goal:
                break
            
            x, y = current
            for dx, dy in [(1,0), (-1,0), (0,1), (0,-1)]:
                nx, ny = x + dx, y + dy
                if (0 <= nx < COLS and 0 <= ny < ROWS and 
                    (nx, ny) not in visited and (nx, ny) not in self.snake[1:]):
                    queue.append((nx, ny))
                    visited[(nx, ny)] = current

        path = []
        if goal in visited:
            node = goal
            while node != start:
                path.append(node)
                node = visited[node]
            path.reverse()
        
        return path
    
    def a_star(self, start, goal):
        if start == goal:
            return []
            
        heap = [(0, start)]
        g_score = {start: 0}
        visited = {start: None}

        while heap:
            current_f, current = heapq.heappop(heap)
            
            if current == goal:
                break
            
            x, y = current
            for dx, dy in [(1,0), (-1,0), (0,1), (0,-1)]:
                nx, ny = x + dx, y + dy
                if 0 <= nx < COLS and 0 <= ny < ROWS and (nx, ny) not in self.snake[1:]:
                    tentative_g = g_score[current] + 1
                    
                    if tentative_g < g_score.get((nx, ny), float('inf')):
                        visited[(nx, ny)] = current
                        g_score[(nx, ny)] = tentative_g
                        f_score = tentative_g + self.manhattan_distance((nx, ny), goal)
                        heapq.heappush(heap, (f_score, (nx, ny)))

        path = []
        if goal in visited:
            node = goal
            while node != start:
                path.append(node)
                node = visited[node]
            path.reverse()
        
        return path

    def find_path(self):
        if self.algorithm == "BFS":
            return self.bfs(self.snake[0], self.food)
        elif self.algorithm == "A*":
            return self.a_star(self.snake[0], self.food)
        else:
            return []

    def update(self):
        if self.game_over:
            return
            
        if not self.path:
            self.path = self.find_path()
            
        if self.path:
            new_head = self.path.pop(0)
            self.snake.insert(0, new_head)
            self.visited_cells.add(new_head)
            self.steps += 1
            
            if new_head == self.food:
                self.score += 1
                self.food = self.generate_food()
                self.path = []  # Tìm đường mới
            else:
                self.snake.pop()
                
            # Kiểm tra va chạm với chính mình
            if new_head in self.snake[1:]:
                self.game_over = True
        else:
            # Không tìm được đường
            self.game_over = True

    def draw(self, surface):
        # Vẽ nền
        map_rect = pygame.Rect(self.x_offset, 0, MAP_WIDTH, MAP_HEIGHT)
        pygame.draw.rect(surface, DARK_GRAY, map_rect)
        
        # Vẽ grid
        for x in range(0, MAP_WIDTH, CELL_SIZE):
            pygame.draw.line(surface, GRAY, 
                           (self.x_offset + x, 0), 
                           (self.x_offset + x, MAP_HEIGHT))
        for y in range(0, MAP_HEIGHT, CELL_SIZE):
            pygame.draw.line(surface, GRAY, 
                           (self.x_offset, y), 
                           (self.x_offset + MAP_WIDTH, y))
        
        # Vẽ đường đi đã thăm (mờ)
        for pos in self.visited_cells:
            if pos not in self.snake:
                x, y = pos
                color = tuple(c // 4 for c in self.color)
                pygame.draw.rect(surface, color, 
                               (self.x_offset + x*CELL_SIZE + 2, y*CELL_SIZE + 2, 
                                CELL_SIZE - 4, CELL_SIZE - 4))
        
        # Vẽ rắn
        for i, (x, y) in enumerate(self.snake):
            color = self.color if i == 0 else tuple(int(c * 0.7) for c in self.color)
            pygame.draw.rect(surface, color, 
                           (self.x_offset + x*CELL_SIZE, y*CELL_SIZE, CELL_SIZE, CELL_SIZE))
            pygame.draw.rect(surface, WHITE, 
                           (self.x_offset + x*CELL_SIZE, y*CELL_SIZE, CELL_SIZE, CELL_SIZE), 1)
        
        # Vẽ thức ăn
        fx, fy = self.food
        pygame.draw.rect(surface, RED, 
                       (self.x_offset + fx*CELL_SIZE, fy*CELL_SIZE, CELL_SIZE, CELL_SIZE))
        
        # Vẽ thông tin trên màn hình game
        info_y = MAP_HEIGHT + 10
        status = "RUNNING" if not self.game_over else "GAME OVER"
        status_color = self.color if not self.game_over else RED
        
        # Tên thuật toán với viền
        title_text = big_font.render(f"{self.algorithm}", True, self.color)
        title_bg = pygame.Rect(self.x_offset + 5, info_y - 5, 150, 35)
        pygame.draw.rect(surface, BLACK, title_bg)
        pygame.draw.rect(surface, self.color, title_bg, 2)
        surface.blit(title_text, (self.x_offset + 10, info_y))
        
        # Hiển thị điểm số lớn trên game
        score_text = big_font.render(f"SCORE: {self.score}", True, WHITE)
        score_bg = pygame.Rect(self.x_offset + 10, 10, 200, 35)
        pygame.draw.rect(surface, BLACK, score_bg)
        pygame.draw.rect(surface, self.color, score_bg, 2)
        surface.blit(score_text, (self.x_offset + 15, 15))
        
        # Hiển thị số bước
        steps_text = font.render(f"STEPS: {self.steps}", True, WHITE)
        steps_bg = pygame.Rect(self.x_offset + 10, 50, 150, 25)
        pygame.draw.rect(surface, BLACK, steps_bg)
        pygame.draw.rect(surface, GRAY, steps_bg, 1)
        surface.blit(steps_text, (self.x_offset + 15, 55))
        
        # Hiển thị độ dài rắn
        length_text = font.render(f"LENGTH: {len(self.snake)}", True, WHITE)
        length_bg = pygame.Rect(self.x_offset + 170, 50, 150, 25)
        pygame.draw.rect(surface, BLACK, length_bg)
        pygame.draw.rect(surface, GRAY, length_bg, 1)
        surface.blit(length_text, (self.x_offset + 175, 55))
        
        # Thống kê chi tiết bên dưới
        stats = [
            f"Score: {self.score}",
            f"Steps: {self.steps}",
            f"Length: {len(self.snake)}",
            f"Efficiency: {(self.score/max(self.steps,1)*100):.2f}%",
            f"Status: {status}"
        ]
        
        for i, stat in enumerate(stats):
            if i == 3:  # Efficiency
                color = GREEN if (self.score/max(self.steps,1)*100) > 5 else GRAY
            elif i == 4:  # Status
                color = status_color
            else:
                color = WHITE
            text = font.render(stat, True, color)
            surface.blit(text, (self.x_offset + 10, info_y + 40 + i * 22))

def main():
    # Tạo 2 game riêng biệt
    game_bfs = SnakeGame((5, 5), "BFS", GREEN, x_offset=0)
    game_astar = SnakeGame((5, 5), "A*", BLUE, x_offset=600)
    
    clock = pygame.time.Clock()
    running = True
    
    print("🐍 Snake AI - Dual Arena Comparison")
    print("🟢 Left Arena: BFS Algorithm")
    print("🔵 Right Arena: A* Algorithm")
    print("📊 So sánh trên 2 bản đồ riêng biệt")
    print("🔄 Phím R: Reset cả 2 game")
    print("❌ Đóng cửa sổ để thoát")
    
    while running:
        clock.tick(8)  # Tốc độ game
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:  # Reset games
                    game_bfs = SnakeGame((5, 5), "BFS", GREEN, x_offset=0)
                    game_astar = SnakeGame((5, 5), "A*", BLUE, x_offset=600)
                    print("🔄 Reset cả 2 game")
        
        # Cập nhật 2 game
        game_bfs.update()
        game_astar.update()
        
        # In thông báo khi ăn mồi
        if game_bfs.score > 0 and game_bfs.steps % 20 == 0:  # Giảm spam
            pass  # Bỏ print để không spam console
        if game_astar.score > 0 and game_astar.steps % 20 == 0:
            pass
        
        # Vẽ màn hình
        win.fill(BLACK)
        
        game_bfs.draw(win)
        game_astar.draw(win)
        
        # Vẽ đường phân cách
        pygame.draw.line(win, WHITE, (600, 0), (600, WINDOW_HEIGHT), 2)
        
        # Vẽ bảng so sánh ở giữa màn hình
        comparison_y = MAP_HEIGHT + 90
        comparison_x = WINDOW_WIDTH // 2 - 150
        
        # Khung so sánh
        comparison_bg = pygame.Rect(comparison_x - 10, comparison_y - 10, 300, 140)
        pygame.draw.rect(win, DARK_GRAY, comparison_bg)
        pygame.draw.rect(win, WHITE, comparison_bg, 2)
        
        # Tiêu đề
        comparison_title = big_font.render("📊 COMPARISON", True, WHITE)
        win.blit(comparison_title, (comparison_x + 60, comparison_y))
        
        # Bảng so sánh điểm
        score_comparison = big_font.render(f"{game_bfs.score} vs {game_astar.score}", True, WHITE)
        win.blit(score_comparison, (comparison_x + 100, comparison_y + 35))
        
        # Màu của người thắng
        if game_bfs.score > game_astar.score:
            winner_text = font.render("🏆 BFS LEADING", True, GREEN)
            win.blit(winner_text, (comparison_x + 85, comparison_y + 65))
        elif game_astar.score > game_bfs.score:
            winner_text = font.render("🏆 A* LEADING", True, BLUE)
            win.blit(winner_text, (comparison_x + 90, comparison_y + 65))
        else:
            winner_text = font.render("🤝 TIE GAME", True, WHITE)
            win.blit(winner_text, (comparison_x + 100, comparison_y + 65))
        
        # Hiệu suất
        bfs_efficiency = (game_bfs.score / max(game_bfs.steps, 1)) * 100
        astar_efficiency = (game_astar.score / max(game_astar.steps, 1)) * 100
        
        efficiency_text = font.render(f"Efficiency: {bfs_efficiency:.1f}% | {astar_efficiency:.1f}%", True, WHITE)
        win.blit(efficiency_text, (comparison_x + 30, comparison_y + 85))
        
        # Tỷ lệ thắng (nếu có nhiều game)
        steps_text = font.render(f"Steps: {game_bfs.steps} | {game_astar.steps}", True, GRAY)
        win.blit(steps_text, (comparison_x + 60, comparison_y + 105))
        
        pygame.display.update()
        
        # Kiểm tra kết thúc
        if game_bfs.game_over and game_astar.game_over:
            print(f"\n🏁 GAME OVER!")
            print(f"🟢 BFS: {game_bfs.score} điểm, {game_bfs.steps} bước")
            print(f"🔵 A*:  {game_astar.score} điểm, {game_astar.steps} bước")
            
            if game_bfs.score > game_astar.score:
                print("🏆 BFS THẮNG!")
            elif game_astar.score > game_bfs.score:
                print("🏆 A* THẮNG!")
            else:
                print("🤝 HÒA!")
            
            # Đợi 3 giây rồi reset
            time.sleep(3)
            game_bfs = SnakeGame((5, 5), "BFS", GREEN, x_offset=0)
            game_astar = SnakeGame((5, 5), "A*", BLUE, x_offset=600)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()