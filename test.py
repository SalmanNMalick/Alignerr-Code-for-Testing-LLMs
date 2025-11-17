# problems/2025-11-16-SalmanNMalik-maximize-convex-hull-area/test.py
import unittest
from src.main import maximize_convex_hull_area

class TestMaximizeConvexHullArea(unittest.TestCase):

    def test_empty(self):
        self.assertEqual(maximize_convex_hull_area([]), [])

    def test_two_points(self):
        self.assertEqual(maximize_convex_hull_area([[0,0],[1,1]]), [])

    def test_triangle_max(self):
        pts = [[0,0],[3,0],[0,4]]
        self.assertEqual(maximize_convex_hull_area(pts), [[0,0],[0,4],[3,0]])

    def test_square_vs_triangle(self):
        pts = [[0,0],[0,3],[3,0],[3,3],[1,1]]
        expected = [[0,0],[0,3],[3,0],[3,3]]
        self.assertEqual(maximize_convex_hull_area(pts), expected)

    def test_two_max_area_choose_lex_smaller(self):
        pts = [[-1,-1],[10,10],[10,-10],[-10,10],[-10,-10],[0,0]]
        expected = [[-10,-10],[-10,10],[10,-10],[10,10]]
        self.assertEqual(maximize_convex_hull_area(pts), expected)

    def test_collinear_all(self):
        pts = [[1,1],[2,2],[3,3],[4,4]]
        self.assertEqual(maximize_convex_hull_area(pts), [])

    def test_duplicate_points(self):
        pts = [[1,1],[1,1],[2,2],[3,3]]
        self.assertEqual(maximize_convex_hull_area(pts), [])

    def test_large_coordinates(self):
        pts = [[-1000000000,0],[1000000000,0],[0,1000000000]]
        hull = maximize_convex_hull_area(pts)
        self.assertEqual(len(hull), 3)
        self.assertIn([0,1000000000], hull)

    def test_lex_order_tiebreaker(self):
        pts = [[0,0],[5,0],[0,12], [1,0],[0,1],[100,100]]
        expected = [[0,0],[0,12],[5,0]]
        self.assertEqual(maximize_convex_hull_area(pts), expected)

    def test_minimal_hull(self):
        pts = [[0,0],[1,0],[0,1],[2,2]]
        expected = [[0,0],[1,0],[2,2]]
        self.assertEqual(maximize_convex_hull_area(pts), expected)


if __name__ == "__main__":
    unittest.main(verbosity=2)