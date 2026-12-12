def solution(picture, k):
    answer = []
    alpha = ""
    a = 0
    for i in picture:
        for j in i:
            alpha += j * k
        for _ in range(k):
            answer.append(alpha)
            a += 1
        alpha = ""
    return answer