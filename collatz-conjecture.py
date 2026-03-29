def collatz(n):
    if(n == 1):
        return 1

    if n % 2 == 0: # If n is even
        return n / 2

    return 3 * n + 1 # If n is odd


if __name__ == "__main__":
    number = 57165
    depth = 0
    while number != 1:
        number = collatz(number)
        depth += 1
        print(f"value: {number}")
        print(f"depth: {depth}")
        print()

