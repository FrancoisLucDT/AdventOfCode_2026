import fileinput

idList = []
idCountList = []
    
with fileinput.input("input1.txt") as f:
    for item in f:
        id = int(item.strip())
        if id not in idList:
            idList.append(id)
            idCountList.append(1)
        else:
            idCountList[idList.index(id)] += 1

joinedList = list(zip(idList, idCountList))

joinedList.sort(key=lambda x: x[1])

print(joinedList[0][0]*joinedList[1][0]*joinedList[2][0])
