def solution(numbers, target):
    sums = [0]
    for num in numbers:
        sums = [ s + num for s in sums] + [ s - num for s in sums]
    return sums.count(target)