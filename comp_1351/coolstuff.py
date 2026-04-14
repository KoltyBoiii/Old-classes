import dudraw
import random

def main():
    rcolor_1 = random.randint(1,255)
    rcolor_2 = random.randint(1,255)
    rcolor_3 = random.randint(1,255)
    z = 1
    x = random.random()
    y = random.random()
    dudraw.set_canvas_size(1000, 1000)
    while z == 1:
        rcolor_1 = random.randint(1,255)
        rcolor_2 = random.randint(1,255)
        rcolor_3 = random.randint(1,255)
        
        
        dudraw.set_pen_color_rgb(rcolor_1, rcolor_2, rcolor_3)
        x = random.random()
        y = random.random()
        dudraw.filled_square(x, y, 0.005)
        dudraw.show(1)



if __name__ == "__main__":
    main()