def main():

    name_data = {}
    with open("yob2021.txt", "r") as file:
        for line in file:
            info_for_name = line.rstrip().split(",")
            name = info_for_name[0]
            frequency = info_for_name[2]
            if name in name_data:
                name_data[name]+=int(frequency)
            else:
                name_data[name]=int(frequency)
        # babiez = 0
        # for num in name_data.values():
        #     if num > 10000:
        #         babiez += 1
        # print(babiez)
        # names = 0
        # for num in name_data.keys():
        #     if num[0] == "Z":
        #         names += 1
        # print(names)
        # x = 0
        # for pair in name_data.items():
        #     if pair[0][0] == "G" and pair[1] > 7500:
        #         x += 1
        # print(x)



    months = {"January" : 1,
        "February" : 2,
        "March":3,
        "April":4,
        "May":5,
        "June":6,
        "July":7,
        "August":8,
        "September":9,
        "October":10,
        "November":11,
        "December":12}

    new_dict = {}
    for month in months.items():
        new_dict[month[1]] = month[0]

    print(new_dict)



if __name__ == "__main__":
    main()