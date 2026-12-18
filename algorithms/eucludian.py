def gcd(a, b):
       while b:
              a,b = b, a % b
       return a


numbers = [48, 1, 18, 0, 36]
for i in range(len(numbers)):
       for j in range(i + 1, len(numbers)):
              factor = gcd(numbers[i], numbers[j])
              print(f"The GCD of {numbers[i]} and {numbers[j]} is: {factor}")
