# Name: Nitin Singh Choudhari
# Roll Number: RU-25-10910
# Unit: 2
# Question: 2.2

operations = 0  # global counter


def count_operation():
    global operations
    operations += 1


def factorial(n):
    return 1 if n <= 1 else n * factorial(n - 1)


def fibonacci(n):
    return n if n <= 1 else fibonacci(n - 1) + fibonacci(n - 2)


def recursive_sum(items):
    return 0 if not items else items[0] + recursive_sum(items[1:])


def binary_search(items, target, low, high):
    if low > high:
        return -1
    mid = (low + high) // 2
    if items[mid] == target:
        return mid
    if items[mid] > target:
        return binary_search(items, target, low, mid - 1)
    return binary_search(items, target, mid + 1, high)


def greet(name, message="Welcome"):  # default argument
    local_text = f"{message}, {name}!"  # local variable
    return local_text


def read_list():
    return [int(x) for x in input("Numbers separated by space: ").split()]


while True:
    print("\n1. Factorial\n2. Fibonacci\n3. List sum & binary search")
    print("4. Arguments & scope demo\n5. Data pipeline\n6. Exit")
    choice = input("Choice: ").strip()
    try:
        if choice in ("1", "2"):
            n = int(input("n: "))
            limit = 500 if choice == "1" else 30
            if not 0 <= n <= limit:
                print(f"Enter n from 0 to {limit}.")
                continue
            if choice == "1":
                print("Factorial:", factorial(n))
            else:
                print("Series:", [fibonacci(i) for i in range(n)])
        elif choice == "3":
            data = sorted(read_list())
            target = int(input("Search for: "))
            print("Sorted list:", data)
            print("Sum:", recursive_sum(data))
            pos = binary_search(data, target, 0, len(data) - 1)
            print("Not found" if pos == -1 else f"Found at index {pos}")
        elif choice == "4":
            name = input("Name: ")
            print(greet(name))
            print(greet(message="Hello", name=name))  # keyword arguments
        elif choice == "5":
            data = read_list()
            clean = list(filter(lambda x: x >= 0, data))
            print("Without negatives:", clean)
            print("Evens:", list(filter(lambda x: x % 2 == 0, clean)))
            print("10% discount:", list(map(lambda x: round(x * 0.9, 2), clean)))
            print("Squares:", list(map(lambda x: x ** 2, clean)))
        elif choice == "6":
            print("Total operations:", operations)
            break
        else:
            print("Invalid choice.")
            continue
        count_operation()
        print("Operations so far:", operations)
    except ValueError:
        print("Invalid input. Use whole numbers.")
    except RecursionError:
        print("List is too large for recursion.")
