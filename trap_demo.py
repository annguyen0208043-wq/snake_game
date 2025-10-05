import pygame
import sys
from collections import deque
import heapq
import time

# Cấu hình
WIDTH, HEIGHT = 1000, 700
COLS, ROWS = 25, 17
CELL_SIZE = 25

# Màu sắc
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
GRAY = (128, 128, 128)
ORANGE = (255, 165, 0)
PURPLE = (128, 0, 128)
LIGHT_ORANGE = (255, 200, 150)
LIGHT_PURPLE = (200, 150, 255)
YELLOW = (255, 255, 0)

pygame.init()
win = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("BFS vs A* - Thuc te minh hoa")


try:
    font = pygame.font.SysFont('arial', 20)  
    big_font = pygame.font.SysFont('arial', 28, bold=True)
except:
    # Fallback nếu không tìm thấy Arial
    font = pygame.font.Font(None, 24)
    big_font = pygame.font.Font(None, 32)

class RealWorldDemo:
    def __init__(self):
        self.reset_scenario()
        
    def reset_scenario(self):
        """Tạo tình huống thực tế: rắn dài, thức ăn trong góc kín"""
        # Đầu rắn
        self.start = (2, 8)
        
        # Thức ăn ở góc kín
        self.goal = (22, 3)
        
        # Tạo thân rắn dài (mô phỏng rắn đã ăn nhiều mồi)
        snake_body = []
        # Thân rắn ngang
        for x in range(2, 15):
            snake_body.append((x, 8))
        # Thân rắn dọc
        for y in range(8, 15):
            snake_body.append((14, y))
        # Thân rắn ngang dưới
        for x in range(8, 14):
            snake_body.append((x, 14))
            
        self.snake_body = set(snake_body[1:])  # Bỏ đầu rắn
        
        # Tạo bẫy xung quanh thức ăn
        trap_walls = []
        # Tường trên
        for x in range(18, 25):
            trap_walls.append((x, 1))
        # Tường phải
        for y in range(1, 7):
            trap_walls.append((24, y))
        # Tường dưới
        for x in range(20, 25):
            trap_walls.append((x, 6))
        # Tường trái (chỉ để lại 1-2 lối vào)
        for y in range(1, 3):
            trap_walls.append((18, y))
        for y in range(4, 7):
            trap_walls.append((18, y))
        # Lối vào tại (18, 3)
            
        self.walls = set(trap_walls)
        
        # Reset kết quả
        self.bfs_result = None
        self.astar_result = None
        self.show_step_by_step = False
        self.current_step = 0
        
    def manhattan_distance(self, pos1, pos2):
        return abs(pos1[0] - pos2[0]) + abs(pos1[1] - pos2[1])
    
    def is_valid(self, pos):
        x, y = pos
        return (0 <= x < COLS and 0 <= y < ROWS and 
                pos not in self.snake_body and pos not in self.walls)
    
    def bfs_with_stats(self, start, goal):
        """BFS với thống kê chi tiết"""
        if start == goal:
            return [], [], 0
            
        queue = deque([(start, 0)])  # (position, distance)
        visited = {start: None}
        visited_order = []
        nodes_explored = 0
        start_time = time.time()

        while queue:
            current, dist = queue.popleft()
            nodes_explored += 1
            visited_order.append((current, dist))
            
            if current == goal:
                break
            
            x, y = current
            # Thứ tự: phải, xuống, trái, lên (để tạo sự khác biệt với A*)
            for dx, dy in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
                nx, ny = x + dx, y + dy
                next_pos = (nx, ny)
                
                if self.is_valid(next_pos) and next_pos not in visited:
                    queue.append((next_pos, dist + 1))
                    visited[next_pos] = current

        # Truy vết đường đi
        path = []
        if goal in visited:
            node = goal
            while node != start:
                path.append(node)
                node = visited[node]
            path.reverse()
        
        end_time = time.time()
        
        return path, visited_order, {
            'nodes_explored': nodes_explored,
            'path_length': len(path),
            'time_taken': (end_time - start_time) * 1000,  # ms
            'success': len(path) > 0
        }
    
    def astar_with_stats(self, start, goal):
        """A* với thống kê chi tiết"""
        if start == goal:
            return [], [], 0
            
        heap = [(0, start, 0)]  # (f_score, position, g_score)
        g_score = {start: 0}
        visited = {start: None}
        visited_order = []
        nodes_explored = 0
        start_time = time.time()

        while heap:
            current_f, current, current_g = heapq.heappop(heap)
            nodes_explored += 1
            visited_order.append((current, current_g))
            
            if current == goal:
                break
            
            x, y = current
            # Cùng thứ tự với BFS để so sánh công bằng
            for dx, dy in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
                nx, ny = x + dx, y + dy
                next_pos = (nx, ny)
                
                if self.is_valid(next_pos):
                    tentative_g = g_score[current] + 1
                    
                    if tentative_g < g_score.get(next_pos, float('inf')):
                        visited[next_pos] = current
                        g_score[next_pos] = tentative_g
                        
                        # Heuristic: Manhattan distance
                        h_score = self.manhattan_distance(next_pos, goal)
                        f_score = tentative_g + h_score
                        
                        heapq.heappush(heap, (f_score, next_pos, tentative_g))

        # Truy vết đường đi
        path = []
        if goal in visited:
            node = goal
            while node != start:
                path.append(node)
                node = visited[node]
            path.reverse()
        
        end_time = time.time()
        
        return path, visited_order, {
            'nodes_explored': nodes_explored,
            'path_length': len(path),
            'time_taken': (end_time - start_time) * 1000,  # ms
            'success': len(path) > 0
        }
    
    def run_comparison(self):
        """Chạy so sánh và lưu kết quả"""
        print("🧪 Đang chạy BFS...")
        bfs_path, bfs_visited, bfs_stats = self.bfs_with_stats(self.start, self.goal)
        
        print("🧪 Đang chạy A*...")
        astar_path, astar_visited, astar_stats = self.astar_with_stats(self.start, self.goal)
        
        self.bfs_result = {
            'path': bfs_path,
            'visited': bfs_visited,
            'stats': bfs_stats
        }
        
        self.astar_result = {
            'path': astar_path,
            'visited': astar_visited,
            'stats': astar_stats
        }
        
        # In kết quả ra console
        print("\n" + "="*60)
        print("📊 KẾT QUẢ SO SÁNH")
        print("="*60)
        print(f"🟠 BFS:")
        print(f"   - Đường đi: {bfs_stats['path_length']} bước")
        print(f"   - Khám phá: {bfs_stats['nodes_explored']} ô")
        print(f"   - Thời gian: {bfs_stats['time_taken']:.2f}ms")
        print(f"   - Thành công: {'✅' if bfs_stats['success'] else '❌'}")
        
        print(f"🟣 A*:")
        print(f"   - Đường đi: {astar_stats['path_length']} bước")
        print(f"   - Khám phá: {astar_stats['nodes_explored']} ô")
        print(f"   - Thời gian: {astar_stats['time_taken']:.2f}ms")
        print(f"   - Thành công: {'✅' if astar_stats['success'] else '❌'}")
        
        if bfs_stats['success'] and astar_stats['success']:
            efficiency = bfs_stats['nodes_explored'] / astar_stats['nodes_explored']
            print(f"\n🏆 A* hiệu quả hơn BFS {efficiency:.2f} lần!")
            
        if astar_stats['path_length'] <= bfs_stats['path_length']:
            print("🎯 A* tìm được đường ngắn hơn hoặc bằng BFS")
        
    def draw_grid(self, surface):
        """Vẽ lưới"""
        for x in range(0, COLS * CELL_SIZE, CELL_SIZE):
            pygame.draw.line(surface, GRAY, (x, 0), (x, HEIGHT))
        for y in range(0, ROWS * CELL_SIZE, CELL_SIZE):
            pygame.draw.line(surface, GRAY, (0, y), (COLS * CELL_SIZE, y))
    
    def draw_scenario(self, surface):
        """Vẽ tình huống cơ bản"""
        surface.fill(WHITE)
        self.draw_grid(surface)
        
        # Vẽ thân rắn
        for pos in self.snake_body:
            x, y = pos
            pygame.draw.rect(surface, GREEN, (x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE))
            pygame.draw.rect(surface, BLACK, (x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE), 1)
        
        # Vẽ tường bẫy
        for pos in self.walls:
            x, y = pos
            pygame.draw.rect(surface, BLACK, (x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE))
        
        # Vẽ đầu rắn
        x, y = self.start
        pygame.draw.rect(surface, BLUE, (x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE))
        
        # Vẽ thức ăn
        x, y = self.goal
        pygame.draw.rect(surface, RED, (x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE))
        
        # Vẽ chú thích (sử dụng text tiếng Anh để tránh lỗi font)
        legend_x = COLS * CELL_SIZE + 10
        legend_y = 50
        legends = [
            ("BLUE: Snake Head (Start)", BLUE),
            ("RED: Food (Goal)", RED),
            ("GREEN: Snake Body", GREEN),
            ("BLACK: Walls (Trap)", BLACK),
        ]
        
        for i, (text, color) in enumerate(legends):
            text_surface = font.render(text, True, color)
            surface.blit(text_surface, (legend_x, legend_y + i * 30))
    
    def draw_comparison(self, surface):
        """Vẽ kết quả so sánh"""
        self.draw_scenario(surface)
        
        if not self.bfs_result or not self.astar_result:
            return
        
        # Vẽ các ô đã thăm
        max_visited = max(len(self.bfs_result['visited']), len(self.astar_result['visited']))
        
        # BFS visited (cam nhạt)
        for i, (pos, dist) in enumerate(self.bfs_result['visited']):
            if pos not in [self.start, self.goal] and pos not in self.snake_body:
                x, y = pos
                alpha = 50 + (i / max_visited) * 100  # Dần đậm theo thứ tự thăm
                alpha_surface = pygame.Surface((CELL_SIZE, CELL_SIZE))
                alpha_surface.set_alpha(int(alpha))
                alpha_surface.fill(ORANGE)
                surface.blit(alpha_surface, (x * CELL_SIZE, y * CELL_SIZE))
        
        # A* visited (tím nhạt)
        for i, (pos, dist) in enumerate(self.astar_result['visited']):
            if pos not in [self.start, self.goal] and pos not in self.snake_body:
                x, y = pos
                alpha = 70 + (i / max_visited) * 100
                alpha_surface = pygame.Surface((CELL_SIZE, CELL_SIZE))
                alpha_surface.set_alpha(int(alpha))
                alpha_surface.fill(PURPLE)
                surface.blit(alpha_surface, (x * CELL_SIZE, y * CELL_SIZE))
        
        # Vẽ đường đi BFS
        if self.bfs_result['path']:
            points = [(pos[0] * CELL_SIZE + CELL_SIZE//2, pos[1] * CELL_SIZE + CELL_SIZE//2) 
                     for pos in [self.start] + self.bfs_result['path']]
            if len(points) > 1:
                pygame.draw.lines(surface, ORANGE, False, points, 4)
        
        # Vẽ đường đi A*
        if self.astar_result['path']:
            points = [(pos[0] * CELL_SIZE + CELL_SIZE//2, pos[1] * CELL_SIZE + CELL_SIZE//2) 
                     for pos in [self.start] + self.astar_result['path']]
            if len(points) > 1:
                pygame.draw.lines(surface, PURPLE, False, points, 3)
        
        # Vẽ thống kê bên phải
        stats_x = COLS * CELL_SIZE + 10
        stats_y = 200
        
        # Tiêu đề
        title = big_font.render("COMPARISON RESULTS", True, BLACK)
        surface.blit(title, (stats_x, stats_y - 30))
        
        # BFS stats
        bfs_stats = [
            "BFS (Breadth-First Search):",
            f"  Path: {self.bfs_result['stats']['path_length']} steps",
            f"  Explored: {self.bfs_result['stats']['nodes_explored']} cells",
            f"  Time: {self.bfs_result['stats']['time_taken']:.2f}ms",
        ]
        
        for i, text in enumerate(bfs_stats):
            color = ORANGE if i == 0 else BLACK
            text_surface = font.render(text, True, color)
            surface.blit(text_surface, (stats_x, stats_y + i * 20))
        
        # A* stats
        astar_stats = [
            "A* (A-Star Search):",
            f"  Path: {self.astar_result['stats']['path_length']} steps",
            f"  Explored: {self.astar_result['stats']['nodes_explored']} cells", 
            f"  Time: {self.astar_result['stats']['time_taken']:.2f}ms",
        ]
        
        stats_y += 100
        for i, text in enumerate(astar_stats):
            color = PURPLE if i == 0 else BLACK
            text_surface = font.render(text, True, color)
            surface.blit(text_surface, (stats_x, stats_y + i * 20))
        
        # Kết luận
        stats_y += 100
        if (self.bfs_result['stats']['success'] and self.astar_result['stats']['success']):
            efficiency = self.bfs_result['stats']['nodes_explored'] / self.astar_result['stats']['nodes_explored']
            conclusions = [
                "CONCLUSION:",
                f"A* is {efficiency:.1f}x more efficient",
                "A* is smarter than BFS",
                "A* avoids traps better"
            ]
            
            for i, text in enumerate(conclusions):
                color = GREEN if i == 0 else BLACK
                text_surface = font.render(text, True, color)
                surface.blit(text_surface, (stats_x, stats_y + i * 20))

def main():
    demo = RealWorldDemo()
    clock = pygame.time.Clock()
    running = True
    show_comparison = False
    
    print("🎯 Demo thực tế: BFS vs A* - Tránh bẫy thông minh")
    print("📍 Tình huống: Rắn dài cần tìm đường đến thức ăn trong góc kín")
    print("⌨️  SPACE: Chạy so sánh thuật toán")
    print("⌨️  ESC: Thoát")
    
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    print("🚀 Đang chạy so sánh...")
                    demo.run_comparison()
                    show_comparison = True
                elif event.key == pygame.K_r:
                    demo.reset_scenario()
                    show_comparison = False
                    print("🔄 Đã reset tình huống")
                elif event.key == pygame.K_ESCAPE:
                    running = False
        
        if show_comparison and demo.bfs_result and demo.astar_result:
            demo.draw_comparison(win)
        else:
            demo.draw_scenario(win)
            
            # Hướng dẫn
            instructions = [
                "SPACE: Run BFS vs A* comparison",
                "R: Create new scenario", 
                "Observe: A* will be smarter than BFS"
            ]
            
            for i, text in enumerate(instructions):
                text_surface = font.render(text, True, BLACK)
                win.blit(text_surface, (COLS * CELL_SIZE + 10, 300 + i * 25))
        
        pygame.display.flip()
        clock.tick(60)
    
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()