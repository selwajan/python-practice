def count_complete_pulses(values):
    count = 0 
    for i in range(1, len(values)):
        if values[i-1] == 1 and values[i] == 0:
            count +=1 
    if not count: 
        return 0 
    elif values[0] == 1:
        return count-1
    else: 
        return count  



print(count_complete_pulses([0, 1, 0]))              # 1
print(count_complete_pulses([0, 1, 1, 1, 0]))        # 1
print(count_complete_pulses([0, 1, 0, 1, 0]))        # 2
print(count_complete_pulses([1, 1, 0, 1, 0]))        # 1
print(count_complete_pulses([0, 1, 1]))              # 0
print(count_complete_pulses([1, 0]))                 # 0
print(count_complete_pulses([]))                     # 0
print(count_complete_pulses([0, 0, 0]))              # 0
print(count_complete_pulses([0, 1, 0, 1, 1, 0, 1]))  # 2