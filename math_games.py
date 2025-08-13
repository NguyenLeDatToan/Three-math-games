from __future__ import annotations
from dataclasses import dataclass
from typing import Iterable, List, Tuple, Optional
import random

import numpy as np
import sympy as sp
import matplotlib.pyplot as plt

x = sp.symbols('x')

# -----------------------------
# Scatter plot game utilities
# -----------------------------

def generate_points(n: int, x_range: Tuple[int, int], y_range: Tuple[int, int]) -> List[Tuple[int, int]]:
    """Sinh n điểm nguyên ngẫu nhiên trong phạm vi cho trước."""
    xl, xr = x_range
    yl, yr = y_range
    return [(random.randint(xl, xr), random.randint(yl, yr)) for _ in range(n)]


def plot_points(points: Iterable[Tuple[float, float]], limits: Optional[Tuple[float, float, float, float]] = None, hide_labels: bool = True) -> plt.Axes:
    xs = [p[0] for p in points]
    ys = [p[1] for p in points]
    fig, ax = plt.subplots(figsize=(6, 6))
    ax.scatter(xs, ys, color='C0')
    if not hide_labels:
        for (xp, yp) in points:
            ax.text(xp + 0.1, yp + 0.1, f"({xp},{yp})", fontsize=9)
    ax.axhline(0, color='black', linewidth=0.8)
    ax.axvline(0, color='black', linewidth=0.8)
    ax.grid(True, alpha=0.3)
    if limits is not None:
        ax.set_xlim(limits[0], limits[1])
        ax.set_ylim(limits[2], limits[3])
    else:
        # auto limits with some padding
        if xs and ys:
            ax.set_xlim(min(xs) - 1, max(xs) + 1)
            ax.set_ylim(min(ys) - 1, max(ys) + 1)
    ax.set_aspect('equal', adjustable='box')
    return ax


def check_point_answer(true_point: Tuple[float, float], user_x: float, user_y: float, tol: float = 0) -> bool:
    """Kiểm tra đáp án người chơi cho một điểm.
    Nếu tol > 0, cho phép sai số tuyệt đối."""
    return abs(true_point[0] - user_x) <= tol and abs(true_point[1] - user_y) <= tol


# -----------------------------
# Algebra practice utilities
# -----------------------------

@dataclass
class AlgebraProblem:
    expression_left: sp.Expr
    expression_right: sp.Expr
    variable: sp.Symbol = x

    def __str__(self) -> str:
        return f"{sp.sstr(self.expression_left)} = {sp.sstr(self.expression_right)}"


def gen_one_step_problem() -> AlgebraProblem:
    """Tạo bài một bước: ax + b = c với một trong a,b bằng 0 ngẫu nhiên để đơn giản hóa một bước.
    Hoặc dạng x + b = c hoặc a x = c."""
    a = random.choice([0, random.randint(-10, 10)])
    b = random.randint(-20, 20)
    c = random.randint(-20, 20)
    if a == 0:
        # x + b = c
        left = x + b
        right = c
    else:
        # a x = c
        left = a * x
        right = c
    return AlgebraProblem(sp.sympify(left), sp.sympify(right))


def gen_two_step_problem() -> AlgebraProblem:
    """Tạo bài hai bước: a x + b = c với a != 0."""
    a = random.choice([i for i in range(-10, 11) if i != 0])
    b = random.randint(-20, 20)
    c = random.randint(-20, 20)
    left = a * x + b
    right = c
    return AlgebraProblem(sp.sympify(left), sp.sympify(right))


def solve_algebra_problem(problem: AlgebraProblem) -> List[sp.Expr]:
    return sp.solve(sp.Eq(problem.expression_left, problem.expression_right), problem.variable)


# -----------------------------
# Projectile game utilities
# -----------------------------

def make_wall(x_min: int = 1, x_max: int = 10, h_min: int = 1, h_max: int = 8) -> Tuple[int, int]:
    """Sinh vị trí tường (x_wall) và chiều cao (h_wall)."""
    return random.randint(x_min, x_max), random.randint(h_min, h_max)


def trajectory_y(a: float, b: float, c: float, xs: np.ndarray) -> np.ndarray:
    return a * xs**2 + b * xs + c


def trajectory_clear(a: float, b: float, c: float, wall_x: float, wall_h: float) -> bool:
    """Kiểm tra tại x = wall_x, quỹ đạo có cao hơn tường không."""
    yv = a * wall_x**2 + b * wall_x + c
    return yv > wall_h


def plot_projectile_and_wall(a: float, b: float, c: float, wall_x: float, wall_h: float, x_view: Tuple[float, float] = (0, 12)) -> plt.Axes:
    xs = np.linspace(x_view[0], x_view[1], 400)
    ys = trajectory_y(a, b, c, xs)
    fig, ax = plt.subplots(figsize=(7, 5))
    ax.plot(xs, ys, label=f"y={a}x^2+{b}x+{c}")
    # vẽ tường
    ax.vlines(wall_x, 0, wall_h, colors='C3', linewidth=4, label='Wall')
    ax.axhline(0, color='black', linewidth=0.8)
    ax.axvline(0, color='black', linewidth=0.8)
    ax.grid(True, alpha=0.3)
    ax.set_xlim(x_view)
    # auto y-limit
    y_all = np.concatenate([ys, np.array([wall_h])])
    ymin = min(0, float(np.min(y_all)) - 1)
    ymax = float(np.max(y_all)) + 1
    ax.set_ylim(ymin, ymax)
    ax.legend(loc='best')
    return ax


__all__ = [
    'generate_points', 'plot_points', 'check_point_answer',
    'AlgebraProblem', 'gen_one_step_problem', 'gen_two_step_problem', 'solve_algebra_problem',
    'make_wall', 'trajectory_y', 'trajectory_clear', 'plot_projectile_and_wall',
]
