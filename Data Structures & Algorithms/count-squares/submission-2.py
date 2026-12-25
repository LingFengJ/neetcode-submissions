from collections import defaultdict, Counter
class CountSquares:

    def __init__(self):
        self.points = []
    
    def is_diagonal(self, p1, p2):
        x1, y1 = p1
        x2, y2 = p2
        return (x1 - x2)**2 == (y1 - y2)**2 and p1 != p2

    def distance(self, p1, p2):
        x1, y1 = p1
        x2, y2 = p2
        return (x1 - x2)**2 + (y1 - y2)**2

    def add(self, point: List[int]) -> None:
        self.points.append(tuple(point))

    def count(self, point: List[int]) -> int:
        freq = defaultdict(int)
        for pt in self.points:
            freq[pt] += 1
        # print(freq)
        
        res = 0
        myX, myY = point
        for pt in self.points:
            if self.is_diagonal(pt, tuple(point)):
                x, y = pt
                # treat the current point as diagonal
                corner1 = freq.get((myX, y), 0)
                corner2 = freq.get((x, myY), 0)
                res += corner1 * corner2
        return res
        


