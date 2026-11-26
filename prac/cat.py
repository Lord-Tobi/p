numbers = [4, -2, 0, 7, -1, 0, 3]
positive = 0
negative = 0
zero = 0
for num in numbers:
    if num > 0:
        positive += 1
    elif num < 0:
        negative += 1
    elif num == 0:
        zero += 1    
print(f"Positive: {positive}"
      f"\nNegative: {negative}"
      f"\nZero: {zero}"
      )     

words = "Programming"
count = {}
res = ""
for char in words:
    if char in count:
        count[char] += 1
        if count[char] > 1:
            res = char
            break
    else:
        count[char] = 1 
print(f"First repeating character: {res}")
                        
numbers = [2, 3, 2, 5, 3, 2]
freq = {}
for num in numbers:
    if num in freq:
        freq[num] += 1
    else:
        freq[num] = 1
        
for i,j in freq.items():
    print(f"{i} appears {j} times.")    
    
    
    
numbers =  [8, 3, 8, 6, 2, 6]  # Expected second-largest: 6
nums = [8, 3, 10, 6]       # Expected second-largest: 8
nu = [-8, -3, -10, -5]   # Expected second-largest: -5
largest = numbers[0]
sec_large = None
for num in numbers:
    if num > largest:
        sec_large = largest
        largest = num
    elif (sec_large is None and num < largest) or (num < largest and num > sec_large):
        sec_large = num
print(
    f"Largest: {largest}"
      f"\nSecond largest: {sec_large}"
      )


   