# Name: Nitin Singh Choudhari
# Roll Number: RU-25-10910
# Unit: 1
# Question: 1.1

def read_positive(prompt):
    while True:
        try:
            n = int(input(prompt))
            if n > 0:
                return n
            print("Enter a number greater than 0.")
        except ValueError:
            print("Invalid input. Enter a whole number.")


def prime_factors(n):
    factors, d = [], 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors


while True:
    print("\n1. Prime factors & prime check\n2. Armstrong & Palindrome")
    print("3. GCD / LCM\n4. Number pyramid\n5. Future option\n6. Exit")
    choice = input("Choice: ").strip()

    if choice == "1":
        n = read_positive("Number: ")
        f = prime_factors(n)
        print("Prime factors:", f)
        print("Prime" if len(f) == 1 else "Not prime")
    elif choice == "2":
        n = read_positive("Number: ")
        s = str(n)
        total = 0
        for digit in s:
            total += int(digit) ** len(s)
        print("Armstrong" if total == n else "Not Armstrong")
        print("Palindrome" if s == s[::-1] else "Not Palindrome")
    elif choice == "3":
        a = read_positive("First number: ")
        b = read_positive("Second number: ")
        x, y = a, b
        while y:
            x, y = y, x % y
        print("GCD:", x, " LCM:", a * b // x)
    elif choice == "4":
        rows = read_positive("Rows: ")
        for i in range(1, rows + 1):
            print(" " * (rows - i), end="")
            for j in range(1, i + 1):
                print(j, end=" ")
            print()
    elif choice == "5":
        pass  # placeholder for a future option
    elif choice == "6":
        print("Goodbye!")
        break
    else:
        print("Invalid choice, try again.")
        continue
