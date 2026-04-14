import dudraw
def draw_grid(num_x, num_y, list_2):
    for i in range(12):
        dudraw.line(0, i, 10, i)
        for j in range(10):
            dudraw.line(i, 0, i, 12)
            dudraw.text(num_x, num_y, str(list_2[i][j]))
            num_x += 1
        num_y += 1

        # for j in range(10):
    dudraw.show(float('inf'))
def main():

    dudraw.set_x_scale(0, 10)
    dudraw.set_y_scale(0, 12)

    #assign other variables for the placement of the zeros
    num_x = 0.5
    num_y = 0.5
    #make the nested list with the zeros
    rows = 12
    col = 10
    num = 0
    list_2 = []
    for r in range(rows):
        list = []
        for c in range(col):
            list.append(num)
        list_2.append(list) 
    draw_grid(num_x, num_y, list_2)        
if __name__ == "__main__":
    main()