def main():
    greeting = input("Greeting: ")
    new_greeting = value(greeting)
    print(type(new_greeting))

    print(f"${new_greeting}")

def value(greeting):
    greeting = greeting.lower().strip()
    if "hello" in greeting:
        return int(0)
    elif 'h' in greeting[0]:
        return int(20)
    else:
        return int(100)

if __name__ == "__main__":
    main()