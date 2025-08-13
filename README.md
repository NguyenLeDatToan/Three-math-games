# Three Math Games (Python + Colab)

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/NguyenLeDatToan/Three-math-games/blob/main/three_math_games.ipynb)

Ba trò chơi toán học:

- Scatter plot game: Sinh ngẫu nhiên điểm trên mặt phẳng; người chơi nhập tọa độ (x, y). Có chế độ khó với phạm vi lớn hơn.
- Algebra practice: Tạo bài tập một bước và hai bước với số nguyên dương/âm; người chơi nhập đáp án.
- Projectile game: Vẽ "tường" có vị trí/chiều cao ngẫu nhiên; người chơi chỉnh parabol y = ax^2 + bx + c (bằng sliders) để vượt tường. Level 2: nhập a, b, c trực tiếp (không sliders).

## Liên kết Colab (chia sẻ công khai)

- https://colab.research.google.com/github/NguyenLeDatToan/Three-math-games/blob/main/three_math_games.ipynb

## Dùng trên Google Colab

1. Mở Google Colab: https://colab.research.google.com/
2. File → Upload notebook → chọn `three_math_games.ipynb` (hoặc mở trực tiếp từ GitHub sau khi đẩy repo).
3. Chạy các cell theo thứ tự. Notebook có ví dụ, giao diện widgets và kiểm thử cơ bản.

## Cấu trúc dự án

- `math_games.py`: Thư viện hàm hỗ trợ cho ba trò chơi (sinh dữ liệu, chấm điểm, vẽ đồ thị).
- `three_math_games.ipynb`: Notebook Colab chứa giao diện và luồng chơi.
- `requirements.txt`: Phụ thuộc (`sympy`, `numpy`, `matplotlib`, `ipywidgets`).

## Cài đặt cục bộ (tùy chọn)

```bash
python -m venv .venv
.venv\\Scripts\\activate
pip install -r requirements.txt
python -i -c "import math_games as g; print(g.generate_points(1, (-5,5), (-5,5)))"
```

## Tính năng chính trong `math_games.py`

- `generate_points(n, x_range, y_range)` → tạo danh sách điểm ngẫu nhiên.
- `plot_points(points, limits=None, hide_labels=True)` → vẽ điểm (ẩn nhãn tọa độ nếu cần).
- `check_point_answer(true_point, user_x, user_y, tol=0)` → kiểm tra câu trả lời.
- `gen_one_step_problem(), gen_two_step_problem()` → sinh bài đại số; `solve_expression(expr==rhs)` giải đáp án.
- `make_wall(x_min, x_max, h_min, h_max)` → sinh tường; `trajectory_clear(a,b,c, wall_x, wall_h)` kiểm tra parabol vượt tường; `plot_projectile_and_wall(...)` vẽ.

## Submission

- Sau khi pass kiểm thử trong Colab, bật chia sẻ: Anyone with the link → Viewer.
- Đẩy dự án lên GitHub và gửi link Colab/Repo để chấm.
