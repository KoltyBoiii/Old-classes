from random import seed, randint
seed(50505050)
def main():
    w = randint(0, 20)
    h = randint(0, 40)
    rnlist = [[randint(0, 20) for c in range(w)] for r in range(h)]
    print(len(rnlist))
    total_num = 0
    for num in rnlist[5]:
        if num > 6:
            total_num += 1
    print(total_num)

    total_for_avg = 0
    for i in range(len(rnlist[5])):
        total_for_avg += rnlist[5][i]
    avg = total_for_avg / len(rnlist[5])
    print(f"{avg:.1f}")
    
        x += 1  
                
if __name__ == "__main__":
    main()