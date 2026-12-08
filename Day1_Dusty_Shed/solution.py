"""
Set up:
    The input file contains a list of numbers, one per line.
    The code reads the input file, counts the occurrences of each number

Part 1: The elves need to find the three most common numbers in the input file. The final result is the product of these three numbers.
    The code sorts them reversed by frequency, and calculates the product of the three most common numbers.
Part 2: The elves need to find the three least common numbers in the input file. The final result is the product of these three numbers.
    The code sorts them by frequency, and calculates the product of the three least common numbers.


"""
f = open("Day1_Dusty_Shed/input.txt", "r")
input_data = {}
for x in f:
    x = x.strip()
    input_data[x] = input_data.get(x, 0) + 1

f.close()
# Part 1
sorted_data = sorted(input_data.items(), key=lambda x: x[1], reverse=True)
final_result = int(sorted_data[0][0]) * int(sorted_data[1][0]) * int(sorted_data[2][0])
print("Most common:", final_result)

# Part 2
sorted_data = sorted(input_data.items(), key=lambda x: x[1])
final_result = int(sorted_data[0][0]) * int(sorted_data[1][0]) * int(sorted_data[2][0])
print("Least common:", final_result)