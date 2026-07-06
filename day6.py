# raw_list = open("day6list.txt")
# input = raw_list.read()
# fixed_list = ["."]
# fixed_list.extend(input.split())
# spots = (len(fixed_list) - 1) / 5
# curspot = 1
# numlist = []
# while curspot + (int(spots) * 4) <= len(fixed_list) - 1:
#     numlist.append([fixed_list[curspot], fixed_list[curspot + int(spots)], fixed_list[curspot + int(spots) * 2], fixed_list[curspot + int(spots) * 3], fixed_list[curspot + int(spots) * 4]])
#     curspot += 1
# total = 0
# for num1, num2, num3, num4, operator in numlist:
#     if operator == "+":
#         total += int(num1) + int(num2) + int(num3) + int(num4)
#     elif operator == "-":
#         total += int(num1) - int(num2) - int(num3) - int(num4)
#     elif operator == "*":
#         total += int(num1) * int(num2) * int(num3) * int(num4)
#     elif operator == "/":
#         total += int(num1) / int(num2) / int(num3) / int(num4)
# print(total)

import math

def solve_day6_part2(file_path="day6list.txt"):
    try:
        with open(file_path, "r") as f:
            # Read lines, keeping track of raw text alignment
            lines = [line.rstrip("\n") for line in f]
    except FileNotFoundError:
        print(f"Error: Could not find '{file_path}'. Check your file name.")
        return None

    # Filter out empty artifacts but keep rows that define the grid shape
    lines = [line for line in lines if line.strip() or len(line) > 0]
    if not lines:
        return 0

    # Ensure absolute rectangle alignment by right-padding shorter rows
    max_len = max(len(line) for line in lines)
    grid = [line.ljust(max_len, " ") for line in lines]

    # Isolate data rows from the operator row
    number_rows = grid[:-1]
    operator_row = grid[-1]

    # Step 1: Identify which column indices are entirely empty space boundaries
    blank_columns = []
    for col in range(max_len):
        is_blank = all(number_rows[row][col] == " " for row in range(len(number_rows)))
        if is_blank:
            blank_columns.append(col)

    # Step 2: Slice the entire board into separate distinct problem block windows
    # Define start and end column boundaries for each problem block
    block_ranges = []
    start_col = 0
    
    for blank_col in blank_columns:
        if start_col < blank_col:
            block_ranges.append((start_col, blank_col))
        start_col = blank_col + 1
        
    if start_col < max_len:
        block_ranges.append((start_col, max_len))

    grand_total = 0

    # Step 3: Extract and calculate data inside each independent window boundary
    for start, end in block_ranges:
        # Determine the operator corresponding to this block window
        # Check the bottom row inside the start-end boundary for '+' or '*'
        block_operator_segment = operator_row[start:end]
        if "+" in block_operator_segment:
            op = "+"
        elif "*" in block_operator_segment:
            op = "*"
        else:
            continue # Skip segments without clear operational data

        block_numbers = []
        
        # Traverse from right to left column-by-column inside this block window
        for col in range(end - 1, start - 1, -1):
            # Form the vertical multi-digit segment for this single column
            col_chars = "".join(number_rows[row][col] for row in range(len(number_rows)))
            cleaned_num_str = col_chars.strip()
            
            if cleaned_num_str.isdigit():
                block_numbers.append(int(cleaned_num_str))

        # Perform the block's respective math calculation
        if block_numbers:
            if op == "+":
                grand_total += sum(block_numbers)
            elif op == "*":
                grand_total += math.prod(block_numbers)

    return grand_total

if __name__ == "__main__":
    result = solve_day6_part2("day6list.txt")
    if result is not None:
        print(f"Grand Total: {result}")