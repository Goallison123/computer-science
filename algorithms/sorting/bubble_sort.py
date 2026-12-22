"""
Bubble sort is based on the fact that we check every individual element, compare it with the next element and whenever we find 2 consecutive elements out of order, we swap them
"""

def bubble_sort(data):
    n = len(data)

    for i in range(0, n-1): # This one counts how many passes we have made through the list
        for j in range(0, n-i-1): # Swaps the numbers
            if data[j] > data[j+1]:
                temp = data[j]
                data[j] = data[j+1]
                data[j+1] = temp

    return data

elements = [1,6,2,7,4,5,8,4,6,8,0,78,6,0,99]
sort = bubble_sort(elements)
print(sort)
