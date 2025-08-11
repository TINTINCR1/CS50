def main():

    n = input("==> ")
    snake_case = " "

    for a in range(len(n)):
        if n[a].isupper():
            snake_case = snake_case + "_" + n[a].lower()
        else:
            snake_case += n[a]
    print(snake_case)


if __name__ == "__main__":
    main()


