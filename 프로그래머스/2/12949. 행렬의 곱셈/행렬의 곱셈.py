def solution(arr1, arr2):
    ret = []
    for arr in arr1:
        temp = [] 
        for j in range(len(arr)):
            x = 0
            for k in range(len(arr2[0])):
                x += arr[k]*arr2[k][j]
            temp.append(x)
        ret.append(temp)
    return ret

