def add(a, b):
    return a + b


def main():
    a = float(input("First number: "))
    b = float(input("Second number: "))
    print(f"Result: {add(a, b):g}")


if __name__ == "__main__":
    main()
