import fileinput

def getDistance(program):
    pattern = "roygbv"
    lastPosition = 'r'
    distance = 0

    for char in program:
        if char == lastPosition:
            distance += 6
        else:
            distance += (pattern.index(char) - pattern.index(lastPosition)) % 6
        lastPosition = char

    return distance

with fileinput.input("input2.txt") as f:
    program = f.readline().strip()

# First star
print(getDistance(program))

# Second star
program =sorted(program, key=lambda x: 0 if x == 'r' else 1 if x == 'v' else 2 if x == 'b' else 3 if x == 'g' else 4 if x == 'y' else 5)

print(getDistance(program))
