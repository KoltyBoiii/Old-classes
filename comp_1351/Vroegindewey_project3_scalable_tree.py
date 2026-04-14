import dudraw
import random

def christmas_tree(x, y, w, h):
    #presents
    dudraw.set_pen_color(dudraw.RED)
    dudraw.filled_rectangle(0.2 * w + x, 0.35 * h + y, 0.10 * w, 0.1 * h)
    dudraw.set_pen_color(dudraw.BLUE)
    dudraw.filled_rectangle(0.7 * w + x, 0.25 * h + y, 0.07 * w, 0.1 * h)

    dudraw.set_pen_color(dudraw.PINK)
    #first triangle
    dudraw.filled_triangle(0.25 * w + x, 0.70 * h + y, 0.75 * w + x, 0.70 * h + y, 0.5 * w + x, 0.90 * h + y)
    #second triangle
    dudraw.filled_triangle(0.25 * w + x, 0.50 * h + y, 0.75 * w + x, 0.50 * h + y, 0.5 * w + x, 0.80 * h + y)
    #third triangle
    dudraw.filled_triangle(0.25 * w + x, 0.30 * h + y, 0.75 * w + x, 0.30 * h + y, 0.5 * w + x, 0.70 * h + y)
    #stump
    dudraw.set_pen_color(dudraw.ORANGE)
    dudraw.filled_rectangle(0.5 * w + x, 0.25 * h + y, 0.1 * w, 0.05 * h)
    #ornaments
    dudraw.set_pen_color(dudraw.PINK)
    dudraw.filled_ellipse(0.6 * w + x, 0.5 * h + y, 0.025 * w, 0.025 * h)
    dudraw.set_pen_color(dudraw.MAGENTA)
    dudraw.filled_ellipse(0.4 * w + x, 0.7 * h + y, 0.025 * w, 0.025 * h)
    dudraw.set_pen_color(dudraw.YELLOW)
    dudraw.filled_ellipse(0.35 * w + x, 0.45 * h + y, 0.025 * w, 0.025 * h)

    

def main():
    dudraw.set_canvas_size(500, 500)
    dudraw.clear(dudraw.LIGHT_GRAY)
    # dudraw.set_x_scale(0,500)
    # dudraw.set_y_scale(0,500)
    rand1 = random.random()
    rand2 = random.random()
    # Draw four copies of my drawing at different locations and with different sizes
    christmas_tree(rand1, rand2, 0.45, 0.45)
    christmas_tree(rand1, rand2, 0.45, 0.75)
    #christmas_tree(0.05, 0.75, 0.4, 0.1)
    #christmas_tree(0.75, 0.55, 0.1, 0.4)
    #christmas_tree(0.75, 0.25, 0.1, 0.1)
    dudraw.show(float('inf'))
if __name__ == "__main__":
    main()