import dudraw
from math import cos, sin, radians
def draw_circles_right(x: float, y: float, radius: float, n: int):
    if n == 0:
        return
    else:
        draw_circles_right(x + radius, y, radius / 2, n - 1)
        dudraw.circle(x, y, radius)
        dudraw.show(100)

def draw_circles_left(x: float, y: float, radius: float, n: int):
    if n == 0:
        return
    else:
        draw_circles_left(x - radius, y, radius / 2, n - 1)
        dudraw.circle(x, y, radius)
        dudraw.show(100)

def draw_circles_up(x: float, y: float, radius: float, n: int):
    if n == 0:
        return
    else:
        draw_circles_up(x, y + radius, radius / 2, n - 1)
        dudraw.circle(x, y, radius)
        dudraw.show(100)

def draw_circles_down(x: float, y: float, radius: float, n: int):
    if n == 0:
        return
    else:
        draw_circles_down(x, y - radius, radius / 2, n - 1)
        dudraw.circle(x, y, radius)
        dudraw.show(100)

# def draw_circles_diagonal(x: float, y: float, radius: float, n: int):
#     if n == 0:
#         return
#     else:
#         draw_circles_diagonal(x + radius, y + radius, radius / 2, n - 1)
#         dudraw.circle(x, y, radius)
#         dudraw.show(100)

# B. Fractal Tree

# def draw_recursive_tree(x: float, y: float, length: float, angle: float, n: int):
#     if n == 0:
#         pass
#     else:
#         end = end_point(x, y, length, angle)
#         print(f'starting x: {x}, ending x: {end[0]}')
#         print(f'starting y: {y}, ending y: {end[1]}')
#         draw_recursive_tree(end[0], end[1], length / 2, angle + 45, n - 1)
#         draw_recursive_tree(end[0], end[1], length / 2, angle - 45, n - 1)
#         dudraw.line(x, y, end[0], end[1])
#         dudraw.show(100)




# def end_point(start_x:float, start_y:float, length:float, angle:float):
#     end_x = start_x + length * cos(radians(angle))
#     end_y = start_y + length * sin(radians(angle))
#     return (end_x, end_y)


def main():
    draw_circles_right(0.5, 0.5, 0.2, 10)
    draw_circles_left(0.5, 0.5, 0.2, 10)
    draw_circles_up(0.5, 0.5, 0.2, 10)
    draw_circles_down(0.5, 0.5, 0.2, 10)
    # draw_circles_diagonal(0.5, 0.5, 0.2, 10)
    # dudraw.set_pen_color(dudraw.BLUE)
    # draw_recursive_tree(0.5, 0.5, 0.2, 90, 5)
    dudraw.show(float('inf'))




if __name__ == "__main__":
    main()