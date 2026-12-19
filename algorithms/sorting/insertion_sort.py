"""
Insertion sort is done like, takes the first element as already sorted. then takes the next element, compares it with the previous element and if needs swapping,
then it happens otherwsise, not.

This means, we have a final sorted array at a time.
"""

def insertion_sort(data):
    n = len(data)

    for i in range(1, n-1):
        j = i
        while j>0 and data[j] < data[j-1]:
            temp = data[j]
            data[j] = data[j-1]
            data[j-1] = temp
            j = j - 1
    return data


elements = [1,6,2,7,4,5,8,4,6,8,0,78,6,0,99]
sort = insertion_sort(elements)
print(sort)