with open("day5list.txt") as file:
    boarding = [list(line.strip()) for line in file]

def seat_id(boarding_pass):
    for i in range(7):
        if boarding_pass[i] == "F":
            boarding_pass[i] = "0"
        elif boarding_pass[i] == "B":
            boarding_pass[i] = "1"
    row = int("".join(boarding_pass[:7]), 2)
    for i in range(7, 10):
        if boarding_pass[i] == "L":
            boarding_pass[i] = "0"
        elif boarding_pass[i] == "R":
            boarding_pass[i] = "1"
    column = int("".join(boarding_pass[7:]), 2)
    return row * 8 + column

seat_ids = [seat_id(passenger) for passenger in boarding]
print(max(seat_ids))