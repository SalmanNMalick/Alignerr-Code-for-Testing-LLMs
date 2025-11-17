# problems/2025-11-16-SalmanNMalik-maximize-convex-hull-area/buggy.py
from typing import List
from itertools import combinations
import math

def shoelace(subset: List[List[int]]) -> float:
    if len(subset) < 3:
        return 0.0
    n = len(subset)
    area = 0.0
    for i in range(n):
        j = (i + 1) % n
        area += subset[i][0] * subset[j][1]
        area -= subset[j][0] * subset[i][1]
    return abs(area) / 2.0

def maximize_convex_hull_area(points: list[list[int]]) -> list[list[int]]:
    if len(points) < 3:
        return []

    points = sorted(points)  # Lex order
    n = len(points)
    max_area = 0.0
    best_subset = []

    # BUG 1: Starts from 4 instead of 3 → skips triangles!
    for size in range(4, n + 1):
        for combo in combinations(range(n), size):
            subset = [points[i] for i in combo]
            # BUG 2: Does not recompute convex hull → includes internal points
            area = shoelace(subset)
            if area > max_area + 1e-9:
                max_area = area
                best_subset = sorted(subset)
            elif abs(area - max_area) < 1e-9:
                candidate = sorted(subset)
                if candidate < best_subset:  # BUG 3: compares full subset, not hull
                    best_subset = candidate

    return best_subset