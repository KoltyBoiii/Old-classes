def create_dict():
    master_dict = {}
    inner_dict = {}
    attribute = ['color', 'shape', 'size', 'speed']
    value = ['red', 'circle', '50', 'mph']
    for i in range(len(attribute)):
       inner_dict[attribute[i]] = value[i]

    print(inner_dict)


    return dict




def main():
    dict_2d = create_dict()
    print(dict_2d)


    
    





if __name__ == "__main__":
    main()