def getInput(name):
    with open(name+'.txt', 'r') as file:
        list = file.read().strip().split('\n')
    return [int(s) for s in list]

def part1(input):
    maxNb = max(input)+1
    numbersCount = {i: 0 for i in range(1, maxNb + 1)}
    for n in input:
        numbersCount[n] = numbersCount[n] + 1

    sortedList = dict(sorted(numbersCount.items(), key=lambda kv: kv[1], reverse=True))
    keys = list(sortedList.keys())
    print (keys)
    return keys[0] * keys[1] * keys[2]

def part2(input):
    maxNb = max(input)+1
    numbersCount = {i: 0 for i in range(1, maxNb + 1)}
    for n in input:
        numbersCount[n] =  numbersCount[n] + 1

    sortedList = dict(sorted(numbersCount.items(), key=lambda kv: kv[-1], reverse=True))
    counts = {k: v for k, v in sortedList.items() if v != 0}
    keys = list(counts.keys())
    return keys[-1] * keys[-2] * keys[-3]



# input = getInput('sample')
input = getInput('input')

print('>>> part 1:', part1(input))
print('>>> part 2:', part2(input))
