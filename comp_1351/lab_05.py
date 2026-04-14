import dudraw

def draw_wagon()->None:
    """ draw a little red wagon with white wheels. 

    parameters: None
    return: None

    Mostly fills a [0,1]x[0,1] region on a dudraw canvas.
    """
    dudraw.set_pen_color_rgb(255,0,0)             # red
    dudraw.filled_rectangle(0.5, 0.5, 0.45, 0.4)  # body of wagon
    dudraw.set_pen_color_rgb(255,255,255)         # white for wheels
    dudraw.filled_ellipse(0.25, 0.1, 0.1, 0.1)    # left wheel
    dudraw.filled_ellipse(0.75, 0.1, 0.1, 0.1);    # right wheel

def main():
     dudraw.set_canvas_size(500,500)
     dudraw.clear(dudraw.LIGHT_GRAY)
     draw_wagon()
     dudraw.show(float('inf'))
if __name__=="__main__":
     main()