import dudraw
import random

def main():
    x_center = 0.1
    x_vel = 0.05
    radius = 0.1
    dudraw.set_canvas_size()
    while True:
        dudraw.clear()

        #animation
        dudraw.filled_circle(x_center, 0.5, radius)
        x_center += x_vel
        if x_center > 1 - radius or x_center < 0 + radius:
            x_vel *= -1

        if x_vel > 0:
            radius += 0.01
        else:
            radius -= 0.01

        #detect mouse click
        if dudraw.mouse_clicked():
            dudraw.set_pen_color_rgb(random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
        dudraw.show(100)
        #keyboard
        key = dudraw.next_key()
        if key == 's' or key == 'S':
            x_vel *= -1

if __name__ == "__main__":
    main()