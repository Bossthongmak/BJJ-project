"""
float_example = 0.5

print(float_example**2)
"""
# %%
belt_tier = {
    1: "white",
    2: "blue",
    3: "purple",
    4: "brown",
    5: "black"
}

print(belt_tier[1])

# %%
for i in range(1,3):
    print(f"Iteration {i}")
# %%

belt_tier_number_list = []
belt_tier_rank_list = []
for i in range(1,6):
    belt_tier_number_list.append(i)
    belt_tier_rank_list.append(belt_tier[i])

print(belt_tier_number_list)
print(belt_tier_rank_list)
# %%
for i in range(1,6):
    print(f"{i} - {belt_tier[i]}")
# %%
list_of_list_test = []
for i in range(0,2):
    for j in range(0,2):
        list_of_list_test.append([i, j])

print(list_of_list_test)

# %%
belt_tier_number_and_rank_list = []
for i in range(1,6):
    belt_tier_number_and_rank_list.append([i,belt_tier[i]])    

print   (belt_tier_number_and_rank_list)
# %%
list_of_list_test[0] = [0,0]
print(list_of_list_test)
list_of_list_test[0][1] = 5
print(list_of_list_test)
list_of_list_test[0] = [9,9]
print(list_of_list_test)
list_of_list_test[0] = 'Whatever'
print(list_of_list_test)
# %%
