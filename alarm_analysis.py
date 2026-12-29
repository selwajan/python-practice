def count_alarms(alarms):
    counts = {}
    for i in alarms:
        if i not in counts:
            counts[i] = 1 
        else: 
            counts[i] += 1 
    return counts



def most_frequent_alarm(alarms):
    counts = count_alarms(alarms)
    top_value = 0
    top_key = ''
    if not counts:
        return None
    for key, value in counts.items():
        if value > top_value: 
            top_value = value 
            top_key = key  
    return top_key

print(most_frequent_alarm(["motor", "sensor", "motor", "pressure", "sensor", "motor"]))
print(most_frequent_alarm([]))