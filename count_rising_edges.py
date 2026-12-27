def count_rising_edges(values):
    count = 0
    for i in range (1, len(values)):
        if values[i-1] == 0 and values[i] == 1: 
            count += 1
    return count 

print(count_rising_edges([0, 1, 1, 0, 1, 0, 1]))  # 3
print(count_rising_edges([1, 1, 1, 1]))           # 0
print(count_rising_edges([0, 0, 0]))              # 0
print(count_rising_edges([1, 0, 1, 1, 0]))        # 1
print(count_rising_edges([]))                     # 0
print(count_rising_edges([1]))                    # 0
print(count_rising_edges([0, 1]))                 # 1
print(count_rising_edges([1, 0]))                 # 0
print(count_rising_edges([0, 1, 0, 1, 0, 1]))     # 3   