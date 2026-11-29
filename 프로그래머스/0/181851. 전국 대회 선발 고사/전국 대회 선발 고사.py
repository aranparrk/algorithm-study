def solution(rank, attendance):
    answer = []

    for idx, (i, j) in enumerate(zip(rank, attendance)):
        if j:
           answer.append((i, idx))

    answer.sort()
    
    a, b, c = answer[0][1], answer[1][1], answer[2][1]
    
    return 10000 * a + 100 * b + c