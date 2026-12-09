"""
Set up:
Part 1:
Part 2: 
"""
f = open("Day3_Foggy_Forest/input.txt", "r")
input_data = {}
for i, list in enumerate(f):
    input_data[i] = list.strip()
f.close()
print(input_data)
# Part 1
tree_count = 0
for i in range(len(input_data)):
    for j in range(len(input_data[i])-1):
        if input_data[i][j] == "#":
            k =1
            l = 1
            m = 1
            while i+k < len(input_data) and j+k < len(input_data[i]):
                if input_data[i][j+k] == "#" and input_data[i+k][j] == "#" and input_data[i+k][j+k] == "#":
                    tree_count+=1
                k+=1
            k=0
            while i+l < len(input_data) and i+m < len(input_data) and i+l+m < len(input_data):
                while j+m < len(input_data[i]) and j-l >= 0 and j+m-l < len(input_data[i]) and i+l+m < len(input_data):
                    if input_data[i+l][j+m] == "#" and input_data[i+m][j-l] == "#" and input_data[i+l+m][j+m-l] == "#":
                        tree_count+=1
                    m+=1
                m = 1
                l+=1
            l = 1

print(tree_count)
# Part 2