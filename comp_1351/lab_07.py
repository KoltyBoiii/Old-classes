import dudraw

# open 500x500 pixel window
dudraw.set_canvas_size(500,500)
radius = 0.1
x_center = 2*radius
y_center = radius
x_velocity = 0.01
y_velocity = 0.01
while True:
    # clear the previous frame
    dudraw.clear(dudraw.LIGHT_GRAY)
    # draw the next frame of the animation
    dudraw.filled_circle(x_center, y_center, radius)
    # display the image for 50 milliseceonds, which is 20 frames per second
    dudraw.show(50)
    # prepare for next frame by advancing the position of the circle
    x_center = x_center + x_velocity
    y_center += y_velocity
    if x_center + radius > 1 or x_center - radius < 0:
        x_velocity = -x_velocity
    if y_center + radius > 1 or y_center - radius < 0:
        y_velocity = -y_velocity