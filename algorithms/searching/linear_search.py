"""
Linear search is an algoritm that compares every single element in a given array with the target element and whenever it macths the target, it returns its location and found state.
Works well with both sorted and unsorted data.

However, for sorted data, its better to use the other algorithm for efficiency since on a large array of elements, this algorithm would have to check each individual element against the target,
thus taking more time.
"""

import random

elements = []

# This loop is going to append numbers in the range into the array. meaning, we are having a large array.
for i in range(1, 10000):
    elements.append(i)
    print(f"Element added: {elements[i-1]}")  # This is going to print the elements in the array as they are being appended.


# Now, I need a random target number within the range

target = random.randint(1, 10000)

print("The target is:", target)
def linear_search(data, target):
    n = len(data)
    loc = 0

    for i in range(0, n-1):
        if data[i] == target:
            loc = i
            print("Item found at index", loc)
        loc += 1

search = linear_search(elements, target)
print(search)