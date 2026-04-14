# Use pickle to read a dictionary directly from a binary file
import pickle
# open a file, where you stored the pickled data
datafile = open('county_populations.dat', 'rb')
# read the dictionary object out of the file
county_populations = pickle.load(datafile)

# print(county_populations[('Los Angeles County', 'California')])

# print(county_populations[('Denver County', 'California')])

# print(len(county_populations))

county_populations[('Denver County', 'Colorado')] = 713252

# print(len(county_populations))
sum = 0
for population in county_populations.values():
    sum += population

# print(sum)

# for key in county_populations.keys():
#     if key[1] == 'District of Columbia':
#         print(key)

county_populations.pop(('District of Columbia', 'District of Columbia'))
# print(county_populations[('District of Columbia', 'District of Columbia')])
# print(len(county_populations))

sum_nm = 0
for key in county_populations.keys():
    if key[1] == 'New Mexico':
        sum_nm += county_populations[(key[0], key[1])]

# print(sum_nm)

sum_of_states = 0
for key in county_populations.keys():
    if key[1] + ' County' in key[0]:
        sum_of_states += 1

# print(sum_of_states)



unique_name_list = []
for county in county_populations:
    for key in county_populations.keys():
        if county[0] not in key:
            if county[0] in unique_name_list:
                break
            else:
                unique_name_list.append(county[0])
        break



# print(len(unique_name_list))

common_names_list = []
for county in county_populations:
    temp_list = []
    for key in county_populations.keys():
        if county[0] in key:
            temp_list.append(county[0])
    common_names_list.append(temp_list)

# print(common_names_list)

max_val = 0
county = ''
for value in common_names_list:
    if len(value) > max_val:
        max_val = len(value)
        county = value[0]

# print(max_val)
# print(county)


for key in county_populations.keys():
    if key[0] == 'Washington County':
        print(county_populations['Washington County'])