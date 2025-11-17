# problems/2025-11-16-SalmanNMalik-maximize-convex-hull-area/src/main.py
from typing import List
from functools import cmp_to_key
import math

def cross(o: List[int], a: List[int], b: List[int]) -> int:
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

def convex_hull_graham(points: List[List[int]]) -> List[List[int]]:
    if len(points) <= 1:
        return points[:]
    points = sorted(points)
    lower = []
    for p in points:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    upper = []
    for p in reversed(points):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    hull = lower[:-1] + upper[:-1]
    return hull if len(hull) >= 3 else []

def shoelace(hull: List[List[int]]) -> float:
    if len(hull) < 3:
        return 0.0
    area = 0.0
    n = len(hull)
    for i in range(n):
        j = (i + 1) % n
        area += hull[i][0] * hull[j][1]
        area -= hull[j][0] * hull[i][1]
    return abs(area) / 2.0

def maximize_convex_hull_area(points: list[list[int]]) -> list[list[int]]:
    if len(points) < 3:
        return []

    points = sorted(set(tuple(p) for p in points))  # dedup + sort
    points = [list(p) for p in points]
    n = len(points)

    max_area = 0.0
    best_hull = []

    for mask in range(1 << n):
        subset = [points[i] for i in range(n) if (mask & (1 << i))]
        if len(subset) < 3:
            continue
        hull = convex_hull_graham(subset)
        if len(hull) < 3:
            continue
        area = shoelace(hull)
        hull_sorted = sorted(hull)
        if area > max_area + 1e-9:
            max_area = area
            best_hull = hull_sorted
        elif abs(area - max_area) < 1e-9:
            if hull_sorted < best_hull:
                best_hull = hull_sorted

    return best_hull
