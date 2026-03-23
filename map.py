class Map:
    def __init__(self, width, height):
        self.width = width
        self.height = height
    
    def get_neighbors(self, position):
        x, y = position
        neighbors = []
        if x > 0:               neighbors.append((x - 1, y))
        if x < self.width - 1:  neighbors.append((x + 1, y))
        if y > 0:               neighbors.append((x, y - 1))
        if y < self.height - 1: neighbors.append((x, y + 1))
        return neighbors
    
    def heuristic(self, a, b):
        return abs(a[0] - b[0]) + abs(a[1] - b[1])