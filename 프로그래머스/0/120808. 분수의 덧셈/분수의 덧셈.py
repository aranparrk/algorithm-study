def solution(numer1, denom1, numer2, denom2):
    
    denom = denom1 * denom2
    number = numer1 * denom2 + numer2 * denom1
    
    gcd = 1
    
    for i in range(1, number + 1):
        if number % i == 0 and denom % i == 0:
            gcd = i
    
    answer = [number // gcd, denom // gcd]
    return answer