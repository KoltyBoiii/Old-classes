import random
import dudraw

#make the random numbers for the lines
def main():
    x_coord = []
    y_coord = []
    xvel = []
    yvel = []
    NUM_LINES = 20

    for i in range(NUM_LINES + 1):
        x_coord.append(random.random())
    for i in range(NUM_LINES + 1):
        y_coord.append(random.random())
    for i in range(NUM_LINES + 1):
        xvel.append(random.uniform(0, 0.03))
    for i in range(NUM_LINES + 1):
        yvel.append(random.uniform(0, 0.03))
    
    count = 0
    while count < 100:
        dudraw.clear()
        for i in range(NUM_LINES):
            dudraw.set_pen_color_rgb(random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
            dudraw.line(x_coord[i], y_coord[i], x_coord[i + 1], y_coord[i + 1])
            x_coord[i] += xvel[i]
            y_coord[i] += yvel[i]
            if x_coord[i] > 1 or x_coord[i] < 0:
                xvel[i] = -xvel[i]
            if y_coord[i] > 1 or y_coord[i] < 0:
                yvel[i] = -yvel[i]

        dudraw.show(100)
        count += 1

    
    
if __name__ == "__main__":
    main()