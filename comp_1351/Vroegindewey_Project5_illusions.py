import dudraw
#create the background (Black canvas with gray outline)
def background():
    dudraw.clear(dudraw.BLACK)
    dudraw.set_pen_width(1/10/2/2)
    dudraw.set_pen_color(dudraw.GRAY)
    dudraw.line(0, 0, 1, 0)
    dudraw.line(0, 0, 0, 1)
    dudraw.line(1, 1, 0, 1)
    dudraw.line(1, 1, 1, 0)

#define a function that creates the vertical lines
NUM_GAPS = 15
NUM_LINES = NUM_GAPS - 1
def vert_lines(x1, y1, x2, y2):
    for i in range(NUM_GAPS - 1):
        dudraw.line(x1, y1, x2, y2)
        x1 += 1/NUM_GAPS
        x2 += 1/NUM_GAPS

#define a function that creates the horizontal lines
def horizontal_lines(x3, y3, x4, y4):
    for i in range(NUM_GAPS - 1):
        dudraw.line(x3, y3, x4, y4)
        y3 += 1/NUM_GAPS
        y4 += 1/NUM_GAPS

#define a function that makes the white circles for the illusion.
def circles(xcir, ycir, radius):
    dudraw.set_pen_color(dudraw.WHITE)
    for i in range(NUM_LINES):
        for j in range(NUM_LINES):
            dudraw.filled_circle(xcir, ycir, 1/10/2/2/2)
            xcir += 1/NUM_GAPS
        ycir += 1/NUM_GAPS
        xcir = 1/NUM_GAPS
#call every single function
def main():
    background()
    vert_lines(1/NUM_GAPS, 1, 1/NUM_GAPS, 0)
    horizontal_lines(0, 1/NUM_GAPS, 1, 1/NUM_GAPS)
    circles(1/NUM_GAPS, 1/NUM_GAPS, 1/10/2/2/2)
    dudraw.show(float('inf'))
if __name__ == "__main__":
    main()