import random

elements = []

# This loop is going to append numbers in the range into the array. meaning, we are having a large array.
for i in range(1, 10000):
    elements.append(i)
    print(f"Element added: {elements[i-1]}")  # This is going to print the elements in the array as they are being appended.


# Now, I need a random target number within the range

target = random.randint(1, 10000)

print("The target is:", target)

def binary_search(data, target):
    startIndex = 0
    endIndex = len(data) - 1
    midItem = (startIndex + endIndex) // 2

    while startIndex <= endIndex and midItem != target:
        if target < data[midItem]:
            endIndex = midItem - 1
        else:
            startIndex = midItem + 1

        midItem = (startIndex + endIndex) // 2

    return data[midItem]

search = binary_search(elements, target)
print(search)

