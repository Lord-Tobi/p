valid = False
s = "Hello"
while not valid:
    print("True")
    valid = s[:2] == "H"
    
    
    
#39f99ffc5fb87a6b996fd32acc4c509782a46d0f

numbers = [2, 3, 2, 5, 3, 2, 8, 5]
count = 0
for ind,num in enumerate(numbers):
    count += 1 
    
print(f"Number at {ind} is {num}")


def most_frequent_number(numbers):
    if not numbers:
        return None
    frequency = {}
    most_frequent = None
    highest_count = 0

    for num in numbers:
        if num in frequency:
            frequency[num] += 1 
        else:
            frequency[num] = 1
    for num, count in frequency.items():
        # What condition should go here?
        if count > highest_count:
            highest_count = count
            most_frequent = num
            
    return most_frequent

print(most_frequent_number([2, 3, 2, 5, 3, 2, 8, 5]))
print(most_frequent_number([4, 4, 7, 7, 9]))
print(most_frequent_number([-2, -2, -5, -2]))
print(most_frequent_number([]))