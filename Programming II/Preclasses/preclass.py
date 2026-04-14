import dudraw

# Draw a small ladybug (total height 0.08, width approx 0.11)
# at position (x, y)
def draw_ladybug(x, y):
    # Draw ladybug head (small black circle, a bit to right of center
    dudraw.set_pen_color(dudraw.BLACK)
    dudraw.filled_circle(x+0.04, y, 0.02)
    # Draw the body
    dudraw.set_pen_color(dudraw.RED)
    dudraw.filled_circle(x, y, 0.04)
    dudraw.set_pen_color(dudraw.BLACK)
    dudraw.circle(x, y, 0.04)  
    dudraw.line(x-0.04, y, x+0.04, y)
    #  Draw the black spots
    spots = [(-0.02, 0.015), (0.02, 0.015), (-0.02, -0.015), (0.02, -0.015), (0, 0.025), (0, -0.025)]
    for spot in spots:
        dudraw.filled_circle(x+spot[0], y+spot[1], 0.005)
    # Draw the antennae
    dudraw.line(x+0.04, y, x+0.07, y+0.01)
    dudraw.line(x+0.04, y, x+0.07, y-0.01)

def main():
    # set up the dudraw canvas
    dudraw.set_canvas_size(400, 400)

    # no call to dudraw.set_x_scale() or dudraw.set_y_scale()
    # means we are accepting the default of x in [0, 1] and y in [0, 1]

    # initialize the position of the rocket
    x = 0
    y = 0.125

    key = ''
    # main animation loop (infinite loop, quits when user enters 'q' or 'Q'
    while key.lower() != 'q':
        # clear background
        dudraw.clear()

        # redraw the next frame.
        draw_ladybug(x, y)

        # display the frame and pause (20 milliseconds = 50 frames per second)
        dudraw.show(20)

        # Prepare for the next frame by moving rocket, upwards one pixel
        x += .0025
        # Save keypress to check for 'q' next time through the loop
        key = dudraw.next_key()
    # insert your code here

if __name__ == "__main__":
    main()