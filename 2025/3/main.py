def getInput(name):
    with open(name+'.txt', 'r') as file:
        return file.read().strip().split('\n')

def getMaxTwoDigitNumber(line):
    maxFirstNum = getMaxWithIndex(list(line), True)
    maxIndex = maxFirstNum[1]
    maxSecondNum = getMaxWithIndex(list(line)[(maxIndex+1):], False)
    return str(maxFirstNum[0]) +  str(maxSecondNum[0])

"""AHAHAHAHAHAHAwful"""
def getMaxTwelveDigitNumber(line):
    max_1_Num = getMaxWithIndexKeepEnoughSpace(list(line), 11)
    print('     > ',max_1_Num)
    max_2_Num = getMaxWithIndexKeepEnoughSpace(list(line)[(max_1_Num[1]+1):], 10)
    print('     > ',max_2_Num)
    max_3_Num = getMaxWithIndexKeepEnoughSpace(list(line)[(max_1_Num[1]+max_2_Num[1]+2):], 9)
    print('     > ',max_3_Num)
    max_4_Num = getMaxWithIndexKeepEnoughSpace(list(line)[(max_1_Num[1]+max_2_Num[1]+max_3_Num[1]+3):], 8)
    print('     > ',max_4_Num)
    max_5_Num = getMaxWithIndexKeepEnoughSpace(list(line)[(max_1_Num[1]+max_2_Num[1]+max_3_Num[1]+max_4_Num[1]+4):], 7)
    print('     > ',max_5_Num)
    max_6_Num = getMaxWithIndexKeepEnoughSpace(list(line)[(max_1_Num[1]+max_2_Num[1]+max_3_Num[1]+max_4_Num[1]+max_5_Num[1]+5):], 6)
    print('     > ',max_6_Num)
    max_7_Num = getMaxWithIndexKeepEnoughSpace(list(line)[(max_1_Num[1]+max_2_Num[1]+max_3_Num[1]+max_4_Num[1]+max_5_Num[1]+max_6_Num[1]+6):], 5)
    print('     > ',max_7_Num)
    max_8_Num = getMaxWithIndexKeepEnoughSpace(list(line)[(max_1_Num[1]+max_2_Num[1]+max_3_Num[1]+max_4_Num[1]+max_5_Num[1]+max_6_Num[1]+max_7_Num[1]+7):], 4)
    print('     > ',max_8_Num)
    max_9_Num = getMaxWithIndexKeepEnoughSpace(list(line)[(max_1_Num[1]+max_2_Num[1]+max_3_Num[1]+max_4_Num[1]+max_5_Num[1]+max_6_Num[1]+max_7_Num[1]+max_8_Num[1]+8):], 3)
    print('     > ',max_9_Num)
    max_10_Num = getMaxWithIndexKeepEnoughSpace(list(line)[(max_1_Num[1]+max_2_Num[1]+max_3_Num[1]+max_4_Num[1]+max_5_Num[1]+max_6_Num[1]+max_7_Num[1]+max_8_Num[1]+max_9_Num[1]+9):], 2)
    print('     > ',max_10_Num)
    max_11_Num = getMaxWithIndexKeepEnoughSpace(list(line)[(max_1_Num[1]+max_2_Num[1]+max_3_Num[1]+max_4_Num[1]+max_5_Num[1]+max_6_Num[1]+max_7_Num[1]+max_8_Num[1]+max_9_Num[1]+max_10_Num[1]+10):], 1)
    print('     > ',max_11_Num)
    max_12_Num = getMaxWithIndexKeepEnoughSpace(list(line)[(max_1_Num[1]+max_2_Num[1]+max_3_Num[1]+max_4_Num[1]+max_5_Num[1]+max_6_Num[1]+max_7_Num[1]+max_8_Num[1]+max_9_Num[1]+max_10_Num[1]+max_11_Num[1]+11):], 0)
    print('     > ',max_12_Num)

    print(line, '->', str(max_1_Num[0]) + str(max_2_Num[0]) + str(max_3_Num[0]) + str(max_4_Num[0]) + str(max_5_Num[0]) + str(max_6_Num[0]) + str(max_7_Num[0]) + str(max_8_Num[0]) + str(max_9_Num[0]) + str(max_10_Num[0]) + str(max_11_Num[0]) + str(max_12_Num[0]))
    return str(max_1_Num[0]) + str(max_2_Num[0]) + str(max_3_Num[0]) + str(max_4_Num[0]) + str(max_5_Num[0]) + str(max_6_Num[0]) + str(max_7_Num[0]) + str(max_8_Num[0]) + str(max_9_Num[0]) + str(max_10_Num[0]) + str(max_11_Num[0]) + str(max_12_Num[0])

def getMaxWithIndex(line, cantBeLast):
    max = [0, 0]
    secondMax = [0, 0]
    for i in range(len(line)):
        if int(line[i]) > max[0]:
            secondMax = max
            max = [int(line[i]), i]
    if max[1] == len(line)-1 and cantBeLast:
        return secondMax
    else:
        return max

def getMaxWithIndexKeepEnoughSpace(line, minus):
    max = [0, 0]
    for i in range(len(line) - minus):
        if int(line[i]) > max[0]:
            max = [int(line[i]), i]
    return max

def getResult(input):
    maxNumbers = []
    for line in input:
#         maxNumbers.append(getMaxTwoDigitNumber(line)) # part 1
        maxNumbers.append(getMaxTwelveDigitNumber(line)) # part 2
    # print(maxNumbers)
    return sum(map(int, maxNumbers))
# -------------------------------------------------
# input = getInput('sample')
input = getInput('input')

print('    >>> ',getResult(input))
# print ('sample: 3121910778619')
