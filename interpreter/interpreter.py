def main():
    x, y, z = (input("==> : ")).split()
    result = math(x, y, z)
    print("{:.1f}".format(result))

def math(x, y, z):
    if y == "+":
        return float((int(x) + int(z)))
    elif y == "-":
        return float((int(x) - int(z)))
    elif y == "/":
        return float((int(x) / int(z)))
    elif y == "*":
        return float((int(x) * int(z)))

main()
