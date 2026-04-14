def main():
    
    # multiples_of_five = [num for num in range(505) if num % 5 == 0]
    # print(multiples_of_five)

    popular_E_names = ['Emma', 'Evelyn', 'Elizabeth', 'Eleanor', 'Ella', 'Emily', 'Ellie', 'Emilia', 'Eliana', 'Everly', 'Elena', 'Emery', 'Eva', 'Everleigh', 'Eloise', 'Eliza', 'Eden', 'Elliana', 'Elijah', 'Ethan', 'Ezra', 'Elias', 'Ezekiel', 'Eli', 'Easton', 'Everett', 'Emmett', 'Evan', 'Enzo', 'Elliot', 'Elliott', 'Emiliano']
    # popular_e_names = [name.lower() for name in popular_E_names]
    # print(popular_e_names)

    popular_Em_names = [name for name in popular_E_names if name[0] == "E" and name[1] == "m"]
    print(popular_Em_names)

    


if __name__ == "__main__":
    main()