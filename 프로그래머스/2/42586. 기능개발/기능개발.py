def solution(progresses, speeds):
    answer = []
    st = []
    count = 0

    for idx, progress in enumerate(progresses):
        # 남은 기간 계산하는 로직
        lefted = 100 - progress
        if (lefted % speeds[idx]) == 0:
            leftedDays = lefted // speeds[idx]
        else:
            leftedDays = lefted // speeds[idx] + 1
        if len(st) == 0:
            st.append(leftedDays)
            count += 1
            continue
        else:
            temp = st.pop()
            if temp >= leftedDays:
                count += 1
                st.append(temp)
                continue
            else:
                answer.append(count)
                st.append(leftedDays)
                count = 1

    answer.append(count)
    return answer


progresses = [95, 90, 99, 99, 80, 99]
speeds = [1, 1, 1, 1, 1, 1]

print(solution(progresses, speeds))
