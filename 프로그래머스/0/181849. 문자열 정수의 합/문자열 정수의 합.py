def solution(num_str):
    answer = 0
    for i in num_str:
        num = int(i)
        answer += num
    return answer