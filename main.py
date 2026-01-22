def euclidean_algorithm(a, b):
    while b:
        a, b = b, a%b
    return a

def main():
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    if a == b and b == 0:
        print("The greatest common divisor is not defined")
        return

    result = euclidean_algorithm(a, b)
    print("The greatest common divisor of {} and {} is {}".format(a, b, result))

if __name__ == "__main__":
    main()

