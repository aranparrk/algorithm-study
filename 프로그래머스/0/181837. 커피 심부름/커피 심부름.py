def solution(order):
    answer = 0
    for i in order:
        if 'ice' in i:
            if 'americano' in i:
                answer += 4500
            else:
                answer += 5000
        elif 'hot' in i:
            if 'americano' in i:
                answer += 4500
            else:
                answer += 5000
        elif i == 'anything':
            answer += 4500
        elif i == 'americano':
            answer += 4500
        else:
            answer += 5000
    return answer