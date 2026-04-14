import csv

with open('oscar.csv', 'r') as f:
    oscar_winners = list(csv.DictReader(f))


win_counter = {}
for row in oscar_winners:
    name = row["Actor name"]
    if name in win_counter:
        win_counter[name] += 1
    else:
        win_counter[name] = 1
# print(win_counter)

count = 0
for actor in win_counter:
    # print(actor, " ", win_counter[actor])
    if win_counter[actor] > 1:
        count += 1

# print("num of actor with >1 win", count)

actor_list = []
for actor in win_counter:
    if win_counter[actor] > 2:
        actor_list.append(actor)

        print(actor, win_counter[actor])
num_of_actor = 0
avg_age = 0
for row in oscar_winners:
    if int(row["Year"]) <= 1973:
        num_of_actor += 1
        avg_age += int(row["Age"])

print("Average of 1973 and below: ", round(avg_age / num_of_actor))


num_of_actor = 0
avg_age = 0
for row in oscar_winners:
    if int(row["Year"]) >= 1974:
        num_of_actor += 1
        avg_age += int(row["Age"])

print("Average of 1974 and above: ", round(avg_age / num_of_actor))