def main():
    time = (input("==> "))
    meal_time = convert(time)
    converted_time = meal(meal_time)
    print( converted_time)

def convert(time):
    hours, minutes = time.split(":")
    new_time = float(minutes) / 60
    return float(hours) + new_time

def meal(meal_time):
    if meal_time >= 7 and meal_time <= 8:
        meal_time = 'breakfast time'
        return meal_time
    elif meal_time >= 12 and meal_time <= 13:
        meal_time = 'lunch time'
        return meal_time
    elif meal_time >= 18 and meal_time <= 19:
       meal_time = 'dinner time'
       return meal_time
    else:
        return ''

if __name__ == "__main__":
    main()

