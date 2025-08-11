grocery_list = {}

while True:
    try:
       item = input().lower()
       if item not in grocery_list:
        grocery_list[item] = 1
       elif item in grocery_list:
        grocery_list[item] += 1
    except EOFError:
        for key in sorted(grocery_list.keys()):
            print(grocery_list[key], key.upper())
        break
