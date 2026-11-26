seed = id(object())&0xffffffff
def irand():
    global seed
    seed ^= (seed << 13)&0xffffffff
    seed ^= (seed >> 17)
    seed ^= (seed << 5)&0xffffffff
    return float(seed)/(0xffffffff)

#write a fn that shuffles a list of items.
def shuffle_items(items):
    for i in range(len(items)):
        p = int(irand() * len(items))
        items[i],items[p] = items[p],items[i]
    return items
    
    
    # arr1 = items[:5]#[]
    # arr2 = items[5:10]#[]
    
    # arr1 = items[0:10:2]#[]
    # arr2 = items[1:10:2]#[]
        
        
    # mid = len(items)//2
    # quarter = len(items)//4
    
    # for result_index in range(len(items)):
    #     if result_index < quarter:
    #         arr1.append(items[result_index])
    #     elif result_index < mid:
    #         arr2.append(items[result_index])
            
    # return arr1, arr2


items = [((n%7)+1, ['B','O', '+','*','T'][n%5]) for n in range(20)]

# print(shuffle_items(items))


r = shuffle_items(items[:5])
s = shuffle_items(items[0:10:2])

#print(r)
#print(s)

