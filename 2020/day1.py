with open("day1list.txt") as file:
    numbers = list(map(int, file.read().splitlines()))

for number1 in numbers:
    for number2 in numbers:
        for number3 in numbers:
            if number1 + number2 + number3 == 2020:
                print(number1 * number2 * number3)
                exit()
        # if number1 + number2 == 2020:
        #     print(number1 * number2)
        #     exit()