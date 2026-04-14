


def max_of_three(x: int, y: int, z: int) -> int:
    if x >= y and x >= z:
        return x
    elif y >= x and y >= z:
        return y
    else:
        return z




def main():
    assert max_of_three(5, 20, 8) #"20 should be the maximum"       
    assert max_of_three(15, 4, 8) #"15 should be the maximum"       
    assert max_of_three(5, 20, 80)# "80 should be the maximum"       
    assert max_of_three(18, 1, 18)#"18 should be the maximum"
    assert max_of_three(1, 1, 18) #"18 should be the maximum"
    assert max_of_three(-18, -18, -18) # "-18 should be the maximum"
    print("All tests passed!")




if __name__ == "__main__":
    main()