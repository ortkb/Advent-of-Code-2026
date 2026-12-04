inp = open("day3_input.txt").read()

inp = inp.split("\n")
sqCount = 0

all = []
trees = set()

#Get a list containing every character
for row in inp:
    all.append(list(row))

# Get only the coordinates of each tree in a set
for y in range(len(all)):
    for x in range(len(all[y])):
        if all[y][x] == '#':
            trees.add((y, x))

# Assume that current is the top left of a possible square
for current in trees:
    for comparison in trees:
        
        # Only compare current against coordinates that are below & to the right
        if current[0] <= comparison[0] and current[1] <= comparison[1]:

            # Skip if we're comapring current against itself
            if current == comparison:
                continue

            # If we find another tree on the same y-axis, assume it's the top right of a possible square
            if(current[0] == comparison[0]):

                # Get the length of the square
                squareLength = comparison[1] - current[1]

                # Get the coordinates of where the bottom left and bottom right coordinates would be
                # by adding the length of the square to the top left coordinate
                bottomLeft = (current[0]+squareLength, current[1])
                bottomRight = (current[0] + squareLength, current[1] + squareLength)

                # Increment if there are trees in the bottom left and bottom right coordinates
                if bottomLeft in trees and bottomRight in trees:
                    sqCount += 1

print(sqCount)
