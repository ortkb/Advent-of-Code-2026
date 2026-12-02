from collections import Counter

inp = open("day1_input.txt").read()

inpt_list = inp.split("\n")

# Remove blank '' at end of input
inpt_list.pop()

# Convert list to int so we can multiply
inpt_list = list(map(int, inpt_list))   

# Get array of most common -> least common inputs
most_common = Counter(inpt_list).most_common()

# Get multiplied values of 3 most common inputs
print(most_common[0][0] * most_common[1][0] * most_common[2][0])

# Get indexes for least common inputs
listlen = len(most_common)

# Get multiplied values of 3 least common inputs
print(most_common[listlen - 1][0] * most_common[listlen - 2][0] * most_common[listlen - 3][0])
