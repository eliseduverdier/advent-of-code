def getInput(name):
    with open(name+'.txt', 'r') as file:
        return file.read().strip().split('\n')

def addGreenTiles(redTiles):
    withGreenTiles = []
    redTiles.append(redTiles[0])
    for i in range(len(redTiles) - 1):
        coord1 = list(map(lambda x: int(x), redTiles[i].split(',')))
        coord2 = list(map(lambda x: int(x), redTiles[i+1].split(',')))
        if coord1[0] == coord2[0]:
            for c in range(min(coord1[1], coord2[1]), max(coord1[1], coord2[1])+1):
                withGreenTiles.append([c, coord1[0]])
        if coord1[1] == coord2[1]:
            for c in range(min(coord1[0], coord2[0]), max(coord1[0], coord2[0])+1):
                withGreenTiles.append([coord1[1], c])
    return withGreenTiles


def generateTiles(coordinates):
    maxX = 0
    maxY = 0
    for coord in coordinates:
        if coord[0] > maxX:
            maxX = coord[0]
        if coord[1] > maxY:
            maxY = coord[1]
    tiles = [ ['.']*(maxY+2) for i in range(maxX+2)]

    for t in range(len(coordinates)):
        tiles[coordinates[t][0]][coordinates[t][1]] = '#'

    return tiles

def prettyPrint(tiles):
    for i in tiles:
        for j in i:
            print(j, end='')
        print('')

def isInsideShape(x, y, tiles):
    isInside = False # looking from the left. No shape yet
    state = 'outside'
    for col in range(len(tiles[x])):
        # print('       ',state, tiles[x][col])
        if state == 'outside' and tiles[x][col] == '#':
            state = 'going-in'
        if state == 'inside' and tiles[x][col] == '#':
            state = 'going-out'
        if state == 'going-in' and tiles[x][col] == '.':
            state = 'inside'
        if state == 'going-out' and tiles[x][col] == '.':
            state = 'outside'

    return state != 'outside' # inside or in the borders is okay

def allInside(x, y, tiles):
    # print('checking',x,'to',y)
    for i in range(min(x[0], y[0]), max(x[0], y[0])):
        for j in range(min(x[1], y[1]), max(x[1], y[1])):
            if not isInsideShape(i, j, tiles):
                return False
    print('okay for',x,'to',y)
    return True


def calculateArea(c1, c2):
    width = abs(int(c2[1]) - int(c1[1])) + 1
    height = abs(int(c2[0]) - int(c1[0])) + 1
    # print('calculateArea of', coord1, 'to', coord2, ':', width * height)
    return width * height

def getResult(input):
    max = 0
    for coord1 in range(len(input)):
        for coord2 in range(coord1, len(input)):
            if input[coord1] != input[coord2]:
                area = calculateArea(input[coord2], input[coord1])
                if max < area:
                    max = area
    return max

def getResult2(input):
    newCoordinates = addGreenTiles(input)
    tiles = generateTiles(newCoordinates)
    prettyPrint(tiles)

    max = 0
    for coord1 in range(len(newCoordinates)):
        for coord2 in range(coord1, len(newCoordinates)):
            if newCoordinates[coord1] != newCoordinates[coord2]:
                area = calculateArea(newCoordinates[coord2], newCoordinates[coord1])
                # if its big, check if every point is inside the shape, if no, ignore
                if max < area and allInside(
                newCoordinates[coord2],
                newCoordinates[coord1],
                tiles
                ):
                    print('  area',area)
                    max = area
    return max

# -------------------------------------------------
input = getInput('sample')
# input = getInput('input')



print(getResult2(input))
