def count_drops(values):
    count = 0
    for i in range(1, len(values)):
        if values[i - 1] > values[i]:
            count += 1
    return count


print(count_drops([10, 7, 7, 12, 4, 2]), "Expected: 3")
print(count_drops([1, 2, 3, 4]), "Expected: 0")
print(count_drops([8]), "Expected: 0")
print(count_drops([]), "Expected: 0")
print(count_drops([-2, -5, -1, -8]), "Expected: 2")
print(count_drops([5, 5, 5, 5]), "Expected: 0")
print(count_drops([9, 8, 7, 6, 5]), "Expected: 4")
print(count_drops([0, -1, 0, -1, 0]), "Expected: 2")
print(count_drops([100, 1]), "Expected: 1")
print(count_drops([1, 100]), "Expected: 0")