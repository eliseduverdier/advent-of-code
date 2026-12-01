def getInput(name):
    with open(name+'.txt', 'r') as file:
        all = []
        lines = file.read().strip().split('\n')
        for line in lines:
            all.append(list(line))
        return all

def prettyPrint(matrix):
    for i in matrix:
        for j in i:
            print(j, end='')
        print('')
    print('================')

# --------------------------------------- PART 1

def getResult(input):
    countSplit = 0
    countPossiblePaths = 0

    # init beam
    for i in range(len(input[0])):
        if input[0][i] == 'S':
            input[1][i] = '|'

    for i in range(1, len(input)-1):
        for j in range(len(input[i])):
            if input[i][j] == '|' and input[i+1][j] == '.': # continue beam
                input[i+1][j] = '|'
                countPossiblePaths += 0
            if input[i-1][j] == '|' and input[i][j] == '^': # split beam
                countSplit += 1
                countPossiblePaths += 2
                input[i+1][j-1] = '|'
                input[i+1][j+1] = '|'
#     prettyPrint(input)

    return countPossiblePaths
#     return countSplit

# -------------------------------------------------
# input = getInput('sample')
input = getInput('input')
# 4053, 5653 too low
print(' >>> ',getResult(input))
