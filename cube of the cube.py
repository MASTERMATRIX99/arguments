def cube(n):
    return n ** 3


def divisible(x):
    if x % 3 == 0:
        print(cube(x))
    else:
        print("The number is not divisible by 3.")

number = int(input("Enter a number: "))
divisible(number)
