import json

class Character():
    def __init__(self, name, faction, attribute, style, likesF, likesA, likesS):
        self.name = name
        self.faction = faction
        self.attribute = attribute
        self.style = style
        if likesF:
            self.likesF = self.faction
        else:
            self.likesF = None
        if likesA:
            self.likesA = self.attribute
        else:
            self.likesA = None
        self.likesS = likesS
    

Corin = Character("Corin", "Victoria", "Physical", "Attack", True, True, None)

Norma = Character("Norma", "Roscalifer", "Fire", "Stun", True, False, ["Attack", "Rupture"])
Roxy = Character("Roxy", "Roscalifer", "Wind", "Stun", False, False, ["Attack", "Rupture", "Armorer"])
Sunbringer = Character("Sunbringer", "Roscalifer", "Fire", "Armorer", False, False, ["Stun", "Defense", "Armorer"])

Nangong = Character("Nangong", "AoD", "Ether", "Stun", True, False, ["Anomaly"])
Aria = Character("Aria", "AoD", "Ether", "Anomaly", True, False, ["Stun", "Support", "Anomaly"])
Sunna = Character("Sunna", "AoD", "Physical", "Support", True, False, ["Attack"])

Zhao = Character("Zhao", "Krampus", "Ice", "Defense", False, False, ["Attack", "Anomaly", "Support"])
Dialyn = Character("Dialyn", "Krampus", "Physical", "Stun", False, False, ["Attack", "Rupture"])

Soukaku = Character("Soukaku", "HSOS6", "Ice", "Defense", True, True, None)

Piper = Character("Piper", "Calydon", "Physical", "Anomaly", True, False, ["Anomaly"])
Lucy = Character("Lucy", "Calydon", "Fire", "Support", True, True, None, True)

Nekomata = Character("Nekomata", "Hares", "Physical", "Attack", True, True, None)

Koleda = Character("Koleda", "Belobog", "Fire", "Stun", True, True, ["Rupture"])

Qingyi = Character("Qingyi", "NEPS", "Electric", "Stun", True, False, ["Attack"])

JuFufu = Character("Ju Fufu", "Yunkui", "Fire", "Stun", False, False, ["Attack", "Rupture"])

characters = [
    Corin,
    Norma, Roxy, Sunbringer,
    Nangong, Aria, Sunna,
    Zhao, Dialyn,
    Soukaku,
    Piper, Lucy,
    Nekomata,
    Koleda,
    Qingyi,
    JuFufu
    ]

def chooseFaves(char):
    faves = []
    for character in characters:
        if character.name != char.name:
            if char.likesF == character.faction:
                faves.append(character.name)
            elif char.likesA == character.attribute:
                faves.append(character.name)
            elif char.likesS != None:
                for style in char.likesS:
                    if style == character.style:
                        faves.append(character.name)
                        break
    return faves
  
def findSingleLikes():
    for char in characters:
        print(char.name + ": " + str(chooseFaves(char)))

def findPair(char):
    pairs = []
    for character in characters:
        for i in chooseFaves(char):
            if i == character.name:
                for j in chooseFaves(character):
                    if j == char.name:
                        pairs.append(character.name)
    return pairs
    
def findAllPairs():
    pairs = []
    for char in characters:
        for i in range(0, len(findPair(char))):
            pairs.append(sorted([char.name, findPair(char)[i]]))
            for j in range(0, len(pairs) - 1):
                if len(pairs) != 0 and pairs[j] == pairs[len(pairs) - 1]:
                    pairs.pop()
    pairs = sorted(pairs)
    return pairs
    
def findTrio(char1, char2, char3):
    trio = []
    C12 = False
    C13 = False
    C21 = False
    C23 = False
    C31 = False
    C32 = False
    for i in chooseFaves(char1):
        if char2.name == i:
            C12 = True
        elif char3.name == i:
            C13 = True
    for i in chooseFaves(char2):
        if char1.name == i:
            C21 = True
        elif char3.name == i:
            C23 = True
    for i in chooseFaves(char3):
        if char1.name == i:
            C31 = True
        elif char2.name == i:
            C32 = True
            
    if(
        (C12 and C23 and C31) or
        (C13 and C32 and C21) or
        (C12 and C21 and C31) or
        (C12 and C21 and C32) or
        (C13 and C31 and C21) or
        (C13 and C31 and C23) or
        (C23 and C32 and C12) or
        (C23 and C32 and C13)
        ):
        trio.append(char1.name)
        trio.append(char2.name)
        trio.append(char3.name)
    if trio != []:
        return trio
    return None

def findAllTrios():
    trios = []
    tempTrio = []
    for i in characters:
        for j in characters:
            for k in characters:
                if (
                    i != j and
                    j != k and
                    k != i
                    ):
                    tempTrio = findTrio(i, j, k)
                    if tempTrio != None:
                        tempTrio = sorted(tempTrio)
                    for l in range(0, len(trios)):
                        if trios[l] == tempTrio:
                            tempTrio = None
                    if tempTrio != None:
                        trios.append(tempTrio)
    return trios
