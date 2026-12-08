"""
Set up:
Input file contains a string of characters representing waypoints, each character is a waypoint.
The code reads the input file, and calculates the total distance of the path based on the waypoints.
Part 1:
The elves need to find the total distance of the path represented by the input string. The distance is calculated based on the order of waypoints in the string "roygbv". If the next waypoint is the same as the previous one, it adds 6 to the total distance. If the next waypoint is different, it calculates the distance based on their positions in the "roygbv" string.
Part 2: 
The elves need to find the longest path that can be formed using the waypoints in the input string. The longest path is constructed by adding each unique waypoint in the order they appear in the "roygbv" string, multiplied by their occurrences in the input string. The total distance of this longest path is then calculated using the same distance calculation method as in Part 1.
"""
def path_distance(path):
    total_path = 0
    previous_waypoint = "r"
    for next_waypoint in path:
        if previous_waypoint == next_waypoint:
            total_path += 6
        else:
            if waypoints.index(previous_waypoint) > waypoints.index(next_waypoint):
                total_path += 6-waypoints.index(previous_waypoint)+waypoints.index(next_waypoint)
            else:
                total_path += len(waypoints[waypoints.index(previous_waypoint):waypoints.index(next_waypoint)])
        previous_waypoint = next_waypoint
    return total_path
f = open("Day2_Fulminating_Farmland/input.txt", "r")
waypoints = "roygbv"
input_path = f.read()
total_path = path_distance(input_path)
previous_waypoint = "r"
longest_path = ""
f.close()
print(f"Input path: {input_path}")

# Part 1
print(f"Total path: {path_distance(input_path)}")
# Part 2
current_waypoint = 0
while len(longest_path) < len(input_path):
    if waypoints[current_waypoint] not in longest_path:
        longest_path += waypoints[current_waypoint] * input_path.count(waypoints[current_waypoint])
        current_waypoint = current_waypoint-1
    else:
        current_waypoint -=1
print(f"Longest path: {longest_path}")
print(f"Longest path distance: {path_distance(longest_path)}")