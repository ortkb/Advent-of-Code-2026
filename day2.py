inp = open("day2_input.txt").read()

totalSteps = 0

current = 'r'
path = ['r', 'o', 'y', 'g', 'b', 'v']

# Define sort order. We want to start at 'r', then go backwards through 'path'
# r > v > b > g > y > o
def sortOrder(e):
    match e:
        case 'r': return 0
        case 'v': return 1
        case 'b': return 2
        case 'g': return 3
        case 'y': return 4
        case 'o': return 5
        

# Sort the string
inp = sorted(inp, key=sortOrder)
print(inp)


# Get how many 'steps' it takes to get to the next color in the instruction
def getSteps(nextStop):
    global current   

    # if the next stop is the same color as what we're already on, return 6 steps (assume we did a full loop).
    if nextStop == current:
        return 6

    steps = 0
    # Get the number of steps we need to get to the next color
    while nextStop != current:

        steps += 1

        # Get the next step in the path. Wrap around to 'r' if we're on 'y'
        currentIndex = path.index(current)
        nextIndex = currentIndex + 1
        if nextIndex >= 6:
            nextIndex = 0
            
        current = path[nextIndex]
    return steps


for i in inp:
    totalSteps += getSteps(i)
    
print ("final: " + str(totalSteps))
