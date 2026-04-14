import dudraw
import random

def hot_air(x, y, r):
    dudraw.filled_circle(x,y,r)


dudraw.set_canvas_size(500,500)
radius = 0.1
x_center = 2*radius
y_center = radius
x_velocity = 0.01
y_velocity = 0.01



radius2 = 0.1
x_center2 = 2*radius
y_center2 = radius
x_velocity2 = -0.01
y_velocity2 = -0.01


while True:
    rand1 = random.randint(0, 255)
    rand2 = random.randint(0, 255)
    rand3 = random.randint(0, 255)
    dudraw.clear(dudraw.LIGHT_GRAY)
    dudraw.set_pen_color_rgb(rand1, rand2, rand3)
    dudraw.filled_circle(x_center, y_center, radius)
    # circle two
    dudraw.set_pen_color(dudraw.RED)
    dudraw.filled_circle(x_center2, y_center2, radius2)
    #circle three
    dudraw.set_pen_color(dudraw.PINK)
    hot_air(x_center, y_center, radius)
    dudraw.show(50)

    x_center = x_center + x_velocity
    #y_center += y_velocity
    if x_center + radius > 1 or x_center - radius < 0:
        x_velocity = -x_velocity
    if y_center + radius > 1 or y_center - radius < 0:
        y_velocity = -y_velocity
    
    x_center2 = x_center2 + x_velocity2
    y_center2 -= y_velocity2
    if x_center2 + radius > 1 or x_center2 - radius2 < 0:
        x_velocity2 = -x_velocity2
    if y_center2 + radius2 > 1 or y_center2 - radius2 < 0:
        y_velocity2 = -y_velocity2
    
    #if dudraw.mouse_clicked():
        #dudraw.set_pen_color_rgb(random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
    
    key = dudraw.next_key()
    if key == 's' or key == 'S':
        x_velocity *= -1