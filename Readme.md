# 🎮 HƯỚNG DẪN SỬ DỤNG GAME RẮN AI

## 📋 **Tổng quan dự án**

Dự án này có **3 file chính** để học và so sánh các thuật toán AI trong game rắn săn mồi:

| File | Mục đích | Thuật toán | Điểm đặc biệt |
|------|----------|------------|---------------|
| `snake_ai_game.py` | Học BFS cơ bản | BFS | Đơn giản, dễ hiểu |
| `snake_dual_arena.py` | So sánh BFS vs A* | BFS + A* | 2 màn hình riêng biệt |
| `trap_demo.py` | Hiểu ưu điểm của A* | BFS + A* | Các tình huống đặc biệt |

---

## 🚀 **Cách sử dụng từng file**

### 1️⃣ **File: snake_ai_game.py**
**Mục đích:** Học cách thuật toán BFS hoạt động

```bash
python snake_ai_game.py
```

**Đặc điểm:**
- ✅ Rắn xanh tự động di chuyển
- ✅ Sử dụng thuật toán BFS (Breadth-First Search)
- ✅ Luôn tìm đường đi ngắn nhất đến thức ăn
- ✅ Hiển thị điểm số trong console
- ✅ Tốc độ vừa phải để quan sát

**Khi nào dùng:**
- Khi bạn muốn hiểu BFS hoạt động như thế nào
- Để xem rắn di chuyển một cách "có logic"
- Làm quen với game trước khi so sánh

---

### 2️⃣ **File: snake_dual_arena.py**
**Mục đích:** So sánh trực tiếp BFS vs A*

```bash
python snake_dual_arena.py
```

**Điều khiển:**
- **Phím R**: Reset cả 2 game
- **Đóng cửa sổ**: Thoát game

**Đặc điểm:**
- ✅ **2 màn hình riêng biệt** - So sánh công bằng
- ✅ Màn hình trái: Rắn BFS (màu xanh)
- ✅ Màn hình phải: Rắn A* (màu xanh dương)
- ✅ Hiển thị điểm số và hiệu suất real-time
- ✅ Tự động reset khi cả 2 rắn đều chết
- ✅ Thống kê chi tiết cuối game

**Khi nào dùng:**
- Khi muốn thấy rõ sự khác biệt giữa BFS và A*
- Để so sánh hiệu suất một cách khách quan
- Chạy để thấy A* thường thắng BFS

---

### 3️⃣ **File: trap_demo.py**
**Mục đích:** Hiểu tại sao A* thông minh hơn BFS

```bash
python trap_demo.py
```

**Điều khiển:**
- **Phím SPACE**: Chuyển sang scenario tiếp theo
- **Đóng cửa sổ**: Thoát demo

**Đặc điểm:**
- ✅ Các tình huống "bẫy" được thiết kế sẵn
- ✅ Hiển thị đường đi của cả BFS và A*
- ✅ Minh họa tại sao A* hiệu quả hơn
- ✅ Nhiều scenario khác nhau
- ✅ Visualization rõ ràng với màu sắc

**Khi nào dùng:**
- Khi muốn hiểu **TẠI SAO** A* tốt hơn BFS
- Để xem các tình huống cụ thể
- Học về heuristic và Manhattan distance

---

## 📊 **Cách so sánh kết quả**

### **Chạy theo thứ tự:**

1. **Bước 1:** Chạy `snake_ai_game.py` để hiểu BFS
   ```bash
   python snake_ai_game.py
   ```
   - Quan sát cách rắn di chuyển
   - Chú ý điểm số trong console

2. **Bước 2:** Chạy `snake_dual_arena.py` để so sánh
   ```bash
   python snake_dual_arena.py
   ```
   - Quan sát 2 rắn cùng lúc
   - Xem rắn nào điểm cao hơn
   - Để ý hiệu suất (Efficiency)

3. **Bước 3:** Chạy `trap_demo.py` để hiểu sâu hơn
   ```bash
   python trap_demo.py
   ```
   - Nhấn SPACE để xem các scenario
   - Hiểu tại sao A* thông minh hơn

### **Chỉ số quan trọng:**

- **Score (Điểm)**: Số lượng thức ăn đã ăn
- **Steps (Bước)**: Tổng số bước đã di chuyển  
- **Efficiency**: Score/Steps × 100% (càng cao càng tốt)
- **Average Path Length**: Trung bình số bước để đến mỗi thức ăn

---

## 🎯 **Kết quả mong đợi**

### **BFS (Breadth-First Search):**
- ✅ **Ưu điểm**: Luôn tìm đường đi ngắn nhất
- ❌ **Nhược điểm**: Không có tầm nhìn xa, có thể tự gây khó khăn

### **A* (A-Star):**
- ✅ **Ưu điểm**: Thông minh, có tầm nhìn xa, hiệu quả tổng thể
- ✅ **Đặc biệt**: Sử dụng heuristic (Manhattan distance)
- ⭐ **Kết quả**: Thường có điểm cao hơn và ít bước hơn

### **Thống kê thực tế:**
Từ các test trước đây:
- **A* thường nhanh hơn BFS khoảng 3-4 lần**
- **A* có điểm số cao hơn trong thời gian dài**
- **BFS dễ bị "kẹt" khi rắn dài**

---

## 🧪 **Thử nghiệm thực tế**

### **Test nhanh (5 phút):**
1. Chạy `snake_dual_arena.py`
2. Để chạy 5 phút
3. Quan sát rắn nào điểm cao hơn

### **Test chi tiết:**
1. Chạy từng file một
2. Ghi lại điểm số cao nhất
3. So sánh kết quả

### **Test hiểu sâu:**
1. Chạy `trap_demo.py`
2. Nhấn SPACE để xem tất cả scenario
3. Hiểu tại sao A* thông minh hơn

---

## � **Kết luận**

**Thứ tự hiệu suất:**
1. 🥇 **A*** - Tốt nhất cho game thực tế
2. 🥈 **BFS** - Đáng tin cậy nhưng hạn chế

**Bài học:**
- BFS tốt cho tìm đường ngắn nhất **từng bước**
- A* tốt cho chiến lược **tổng thể**
- Trong game Snake, tầm nhìn xa quan trọng hơn đường ngắn

**Ứng dụng thực tế:**
- Game: Dùng A*
- Navigation: Dùng A*
- Puzzle solving: Có thể dùng BFS

---

🎮 **Chúc bạn thử nghiệm vui vẻ!** 🐍