from collections import Counter

def getInput(name):
    with open(name+'.txt', 'r') as file:
        return file.read().strip()

COULEURS = "roygbv"

def part1(programme):
    pos = 0
    total = 0
    for lettre in programme:
        cible = COULEURS.index(lettre)
        pas = 0
        while True:
            pos = (pos + 1) % 6
            pas += 1
            if pos == cible:
                break
        total += pas

    return total

def part2(programme):
    lettres = list(programme)
    pas = 0
    pos = 0
    total = 0
    farthest = ['r','v','b','g','y','o']
    for cible in farthest:
        while cible in lettres:
            i = COULEURS.index(cible)
            pas = (i - pos - 1) % 6 + 1   # MODIFIÉ : distance depuis la position actuelle
            lettres.remove(cible)
            total += pas
            pos = i

    return total

# input = getInput('sample')
# input = 'roygbvroygbvroygbv' # 103
input = getInput('input')

print('>>> part 1:', part1(input))
print('>>> part 2:', part2(input))
