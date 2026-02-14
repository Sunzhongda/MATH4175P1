def division_algorithm(a, b):
    p1, p2 = a, b
    u3, v3 = a, b
    u1, u2 = 1, 0
    v1, v2 = 0, 1
    while v3 != 0:
        q = u3 // v3
        r = u3 % v3
        u1, u2, u3, v1, v2, v3 = (
            v1, v2, v3,
            u1 - q * v1, u2 - q * v2, r
        )
    print(f"{u1}*{p1} + {u2}*{p2} = {u3}")
    return u3, u1, u2  # (gcd, x, y)

def main():
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    gcd_value, x, y = division_algorithm(a, b)
    print("\nResults:")
    print("gcd =", gcd_value)
    print("x =", x)
    print("y =", y)
if __name__ == "__main__":
    main()