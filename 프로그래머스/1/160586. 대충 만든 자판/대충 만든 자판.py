def solution(keymap, targets):
    answer = []
    dict = {}
    for key in keymap:
        for idx, value in enumerate(key):
            dict[value] = min(idx + 1, dict[value]) if value in dict else idx + 1
    for idx, target in enumerate(targets):
        sum = 0
        for digit in target:
            if digit not in dict:
                sum = -1
                break
            sum += dict[digit]
        answer.append(sum)

    return answer
