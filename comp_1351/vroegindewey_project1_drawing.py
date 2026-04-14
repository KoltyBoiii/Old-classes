import dudraw
#this program makes a christmas tree!
def main():

    dudraw.set_canvas_size(400, 400)
   
   #presents
    dudraw.set_pen_color(dudraw.RED)
    dudraw.filled_rectangle(0.2, 0.35, 0.10, 0.1)
    dudraw.set_pen_color(dudraw.BLUE)
    dudraw.filled_rectangle(0.7, 0.25, 0.07, 0.1)

    dudraw.set_pen_color(dudraw.PINK)
    #first triangle
    dudraw.filled_triangle(0.25, 0.70, 0.75, 0.70, 0.5, 0.90)
    #second triangle
    dudraw.filled_triangle(0.25, 0.50, 0.75, 0.50, 0.5, 0.80)
    #third triangle
    dudraw.filled_triangle(0.25, 0.30, 0.75, 0.30, 0.5, 0.70)
    #stump
    dudraw.set_pen_color(dudraw.ORANGE)
    dudraw.filled_rectangle(0.5, 0.25, 0.1, 0.05)
    #ornaments
    dudraw.set_pen_color(dudraw.PINK)
    dudraw.filled_ellipse(0.6, 0.5, 0.025, 0.025)
    dudraw.set_pen_color(dudraw.MAGENTA)
    dudraw.filled_ellipse(0.4, 0.7, 0.025, 0.025)
    dudraw.set_pen_color(dudraw.YELLOW)
    dudraw.filled_ellipse(0.35, 0.45, 0.025, 0.025)
    dudraw.show(100000)

if __name__ == "__main__":
    main()
