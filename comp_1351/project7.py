

def display_game(boxes, player1, player2):
    print("-----  -----  -----  -----  -----  -----\n ", boxes[0],  "    ",  boxes[1], "    ",  boxes[2], "    ",  boxes[3], "    ",  boxes[4], "    ",  boxes[5],"\n-----  -----  -----  -----  -----  -----")    
    t = True
    turns = 0
    while t == True:
        boxval = True
        while boxval == True:
            box_num = int(input(f"{player1}: What box number? "))
            if box_num > 6:
                print("Please choose a box number from 1 to 6.")
            else:
                boxval = False
            candyval = True
            while candyval == True:
                if boxes[box_num - 1] == 0:
                    print("This box is empty. ")
                else:
                    candyval = False
        value = True
        while value == True:
            candy = int(input(f"How much candy would you like to take from box {box_num}? "))
            if candy <= 0 or candy > 7:
                print("Invalid number of candies to take, try again.")
            else:
                value = False
        boxes[box_num - 1] -= candy
        print("-----  -----  -----  -----  -----  -----\n ", boxes[0],  "    ",  boxes[1], "    ",  boxes[2], "    ",  boxes[3], "   ",  boxes[4], "   ",  boxes[5],"\n-----  -----  -----  -----  -----  -----")
        turns += 1
        boxval = True
        while boxval == True:
            box_num2 = int(input(f"{player2}: What box number?"))
            if box_num2 > 6:
                print("Please choose and box number from 1 to 6.")
            else:
                boxval = False
        candyval = True
        while candyval == True:
            if boxes[box_num2 - 1] == 0:
                print("This box is empty. ")
            else:
                candyval = False
        value = True
        while value == True:
            candy2 = int(input(f"How much candy would you like to take from box {box_num2}? "))
            if candy2 <= 0 or candy2 > 7:
                print("Invalid number of candies to take, try again.")
            else:
                value = False
        boxes[box_num2 - 1] -= candy2
        print("-----  -----  -----  -----  -----  -----\n ", boxes[0],  "    ",  boxes[1], "    ",  boxes[2], "    ",  boxes[3], "    ",  boxes[4], "    ",  boxes[5],"\n-----  -----  -----  -----  -----  -----")
        turns += 1
        if boxes[0] == 0 and boxes[1] == 0 and boxes[2] == 0 and boxes[3] == 0 and boxes[4] == 0 and boxes[5] == 0:
            if turns // 2 == 1:
                print(f"{player1} WINS!")
                t = False
            else:
                print(f"{player2} WINS!")
                t = False
            



def main():
    print("There are 6 boxes, each containing 7 pieces of candy.\n""Two players take turns, on your turn, choose a \n""box, and enter how many candies you want to take from that box. \n""You must take at least one piece of candy. The person \n""who takes the last piece wins!")
    player1 = input("Player 1, what is your name?")
    player2 = input("Player 2, what is your name?")
    boxes = [7, 7, 7, 7, 7, 7]
    display_game(boxes, player1, player2)


if __name__ == "__main__":
    main()