from random import randint
from random import random
from dudraw import Color
import dudraw

####### Bouncing Shape ###############
class BouncingShape:
    def __init__(self, x :float, y:float, xv:float, yv:float, s:float):
        self.x_pos = x
        self.y_pos = y
        self.x_vel = xv
        self.y_vel = yv
        self.size = s
        self.color = Color(randint(0, 255), randint(0, 255), randint(0, 255))    

    def move(self):
        self.x_pos += self.x_vel
        self.y_pos += self.y_vel 
        if ((self.x_pos + self.size > 1 and self.x_vel > 0) or 
            (self.x_pos - self.size < 0 and self.x_vel < 0)):
            self.x_vel *= -1

        if ((self.y_pos + self.size> 1 and self.y_vel > 0) or
            (self.y_pos -self.size < 0 and self.y_vel < 0)):
            self.y_vel *= -1  

    def draw(self):
        #We don't know how to draw a generic shape so leave this as is
        pass

class PatrollingSquare(BouncingShape):
     
        def __init__(self, step_count: int = 0):
             self.color = Color(0, 255, 0)
             self.step_count = step_count
             super.__init__(BouncingShape)

        def draw(self):
            dudraw.filled_square(self.x_pos, self.y_pos, self.size)
            
        def move(self):
            self.x_pos += self.x_vel
            self.y_pos += self.y_vel 
            if ((self.x_pos + self.size > 1 and self.x_vel > 0) or 
                (self.x_pos - self.size < 0 and self.x_vel < 0)):
                self.x_vel *= -1

            if ((self.y_pos + self.size> 1 and self.y_vel > 0) or
                (self.y_pos -self.size < 0 and self.y_vel < 0)):
                self.y_vel *= -1 
            self.step_count += 1
            

class BouncingCircle(BouncingShape):
        
        def __init__(self, x, y, xv, yv, s):
             self.color = Color(0, 0, 255)
             super.__init__(BouncingShape)

        def draw(self):
            dudraw.filled_circle(self.x_pos, self.y_pos, self.size)
            pass

class WobblyCircle(BouncingCircle):
     
        def __init__(self, x, y, xv, yv, s):
            self.color = Color(255, 0, 0)
            super.__init__(BouncingCircle)

        def move(self):
            self.x_pos += random(-0.02, 0.02)
            self.y_pos += random(-0.02, 0.02)
            if ((self.x_pos + self.size > 1 and self.x_vel > 0) or 
                (self.x_pos - self.size < 0 and self.x_vel < 0)):
                self.x_vel *= -1

            if ((self.y_pos + self.size> 1 and self.y_vel > 0) or
                (self.y_pos -self.size < 0 and self.y_vel < 0)):
                self.y_vel *= -1 

def main():
    dudraw.set_canvas_size(600, 600)

    list = [BouncingCircle(random(), random(), randint(-1, 1) * 0.02, randint(-1, 1) * 0.02, 0.05), WobblyCircle(random(), random(), randint(-1, 1) * 0.02, randint(-1, 1) * 0.02, 0.05), PatrollingSquare(random(), random(), randint(-1, 1) * 0.04, randint(-1, 1) * 0.04, 0.04)]
    for value in list:
         value.draw()
         value.move()
    # Create a list that contains a BouncingCircle (random positions from 0 to
    # 1, random velocities from -0.02 to 0.02, size 0.05) , WobblyCircle (starting values same 
    # as for BouncingCirle, and a PatrollingSquare (random positions from 0 to 1, random velocities from 
    #                                               -0.04 to 0.04, size 0.04).





if __name__ == "__main__":
    main()