##seed = 0x65c

from itertools import repeat

natures=['Hardy','Lonely','Brave','Adamant','Naughty','Bold','Docile','Relaxed','Impish','Lax',
         'Timid','Hasty','Serious','Jolly','Naive','Modest','Mild','Quiet','Bashful',
         'Rash','Calm','Gentle','Sassy','Careful','Quirky']

def rngAdvance(prev):
    rng = ((prev * 0x41c64e6d) + 0x6073)
    rng % 0x100000000
    return rng & 0xFFFFFFFF

ENCOUNTER_SLOTS = [
    *repeat(0, 20), *repeat(1, 20), *repeat(2, 10), *repeat(3, 10),
    *repeat(4, 10), *repeat(5, 10), *repeat(6, 5), *repeat(7, 5),
    *repeat(8, 4), *repeat(9, 4), 10, 11
]
WATER_ENCOUNTER_SLOTS = [
    *repeat(0, 60), *repeat(1, 30), *repeat(2, 5),
    *repeat(3, 4), 4
]


def getEncounterSlot(i):
    if i < 100:
        return ENCOUNTER_SLOTS[i]
    return -1


def getWaterEncounterSlot(i):
    if i < 100:
        return WATER_ENCOUNTER_SLOTS[i]
    return -1

        
##temp = seed
while(True):
    temp = int(input("Enter Seed: For RTA Players, this will always be 5A0 " ), 16)
    frameRange = int(input("Enter Frame Range: "))
    frameMin = int(input("Enter Minimum Frame: "))
    print("The Encounter Rate for Grass Tiles is 320, Cave Tiles is 160 and Water Tiles is 64. Safari Zone Grass is 400 and Safari Zone Water is 144")
    encounterRate = int(input("Enter Encounter Rate: "))
    wantedEncounterSlot = int(input("Enter Encounter Slot. Input -1 for any: "))
    if(encounterRate == 64 or encounterRate == 144 or encounterRate == 2880):
        waterEncounter = True
    for i in range(0, frameRange):
        encounterable = (temp >> 16) % 2880
        temp = rngAdvance(temp)
        temp1 = temp
        temp1 = rngAdvance(temp1)
        encounterSlot = (temp >> 16) % 100
        level = ((temp1 >> 16) % 31)
        if(waterEncounter):
            encounterSlot = getWaterEncounterSlot(encounterSlot)
        else:
            encounterSlot = getEncounterSlot(encounterSlot)
        if(((wantedEncounterSlot == -1) or (wantedEncounterSlot == encounterSlot)) and i > frameMin):
            temp1 = rngAdvance(temp1)
            nature = (temp1 >> 16) % 25
            pid = -1
            natureFound = False
            occid = 0
            if(encounterable < encounterRate): #144 for safari water
                while(natureFound == False):
                    temp1 = rngAdvance(temp1)
                    pid = (temp1 >> 16)
                    temp1 = rngAdvance(temp1)
                    pid = ((temp1 >> 16) * 65536) + pid
                    occid += 2
                    if(pid % 25 == nature):
                        natureFound = True
                        break
                temp2 = rngAdvance(temp1)
                temp3 = (temp2 >> 16)
                method1 = []
                method2 = []
                method4 = []
                hpIv = temp3 & 31
                method1.append(hpIv)
                atkIv = (temp3 >> 5) & 31
                method1.append(atkIv)
                defIv = (temp3 >> 10) & 31
                method1.append(defIv)
                temp2 = rngAdvance(temp2)
                temp3 = (temp2 >> 16)
                spAtkIv = (temp3 >> 5) & 31
                method1.append(spAtkIv)
                spdefIv = (temp3 >> 10) & 31
                method1.append(spdefIv)
                spdIv = temp3 & 31
                method1.append(spdIv)
                method2.append(spdIv)
                method2.append(spAtkIv)
                method2.append(spdefIv)
                method4.append(hpIv)
                method4.append(atkIv)
                method4.append(defIv)
                temp2 = rngAdvance(temp2)
                temp3 = temp2 >> 16
                spAtkIv = (temp3 >> 5) & 31
                spdefIv = (temp3 >> 10) & 31
                spdIv = temp3 & 31
                method4.append(spAtkIv)
                method4.append(spdefIv)
                method4.append(spdIv)
                method2.append(spAtkIv)
                method2.append(spdefIv)
                method2.append(spdIv)
                natureString = natures[nature]
                foundAbra = False
                ##if(natureString in defNatures):
                ##if(goodStats(method1, natureString) or goodStats(method2, natureString) or goodStats(method4, natureString)):
                print("Frame: " + str(i) + " Encounter Slot: " + str(encounterSlot) + " Nature: "
                      + str(natureString) +  " || " + str(method1) +
                          " || " + str(method2) + " || " + str(method4)
                          + " occ: " + str(occid) + " PID " + hex(pid) + " Level: " + str(level)) #+ " IVs: " + str(hpIv) + "/" + str(atkIv)
        #+ "/" + str(defIv) 
        
    
    
        
