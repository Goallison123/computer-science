"""
Linear search is an algoritm that compares every single element in a given array with the target element and whenever it macths the target, it returns its location and found state.
Works well with both sorted and unsorted data.

However, for sorted data, its better to use the other algorithm for efficiency since on a large array of elements, this algorithm would have to check each individual element against the target,
thus taking more time.
"""

elements = []

# This loop is going to append numbers in the range into the array. meaning, we are having a large array.
for i in range(1, 10000):
    elements.append(i)


# Now, I need a random target number within the range