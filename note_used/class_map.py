import math

class Map:
    def __init__(self, x,y):
        self.x = x
        self.y = y
        self.map = [[0 for a in range(2*x+1)] for b in range(2*y+1)]
        self.map[x][y] = "H"


    def print(self):
        for s in range(self.x):
            print()
            for t in range(self.y):
                print(self.map[s][t], endl="")
    
    def calc_coords(self, dist, deg):
        x_cord = round(math.cos(dir)*dist) // self.x # ændring i x
        y_cord = round(math.sin(dir)*dist) // self.y
        
        new_x = self.x + x_cord
        new_y = self.y + y_cord

        return [new_x, new_y]

    def insert_visited(self, x,y):
        self.map[x][y] = "H"
        self.x = x
        self.y = y


    def insert_val(self,x,y):
        self.map[x][y] = "X"

