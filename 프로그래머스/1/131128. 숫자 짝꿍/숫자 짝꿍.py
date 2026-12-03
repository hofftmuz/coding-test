def solution(X, Y):
    answer = ''
    dictX = {}
    dictY = {}
    newdict = {}
    sortedNewdict = {}
    for x in X:
        if x not in dictX:
            dictX[x] = 1
        else:
            dictX[x] += 1
    for y in Y:
        if y not in dictY:
            dictY[y] = 1
        else:
            dictY[y] += 1
    
    for key in dictX:
        if key not in dictY:
            continue
        else:
            if dictX[key] == dictY[key]:
                newdict[key] = dictX[key]
            else:
                if dictX[key] > dictY[key]:
                    newdict[key] = dictY[key]
                else:
                    newdict[key] = dictX[key]
    
    if len(newdict) == 0:
        answer = "-1"
        return answer
    
    else:
        sortedNewdict = sorted(newdict.items(), reverse=True)
        sortedNewdict = dict(sortedNewdict)
        for key in sortedNewdict:
            tmp = key * sortedNewdict[key]
            answer=answer+tmp
            
    if len(sortedNewdict) == 1 and "0" in sortedNewdict:
        answer = "0"
    
    return answer