"""
Here, we simply look at the minimum element in the whole list and place it in the right position
"""

def selection_sort(data):
    for i in range(0, len(data)-1):
        minIndex = i
        for j in range(i+1, len(data)-1):
            if data[j] < data[minIndex]:
                minIndex = j

        temp = data[i]
        data[i] = data[minIndex]
        data[minIndex] = temp

    return data


elements = [1,6,2,7,4,5,8,4,6,8,0,78,6,0,99]
sort = selection_sort(elements)
print(sort)