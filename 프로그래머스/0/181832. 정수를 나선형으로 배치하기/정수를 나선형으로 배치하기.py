def solution(n):
    answer = [[0] * n for _ in range(n)]
    x, y = 0, 0
    d = 0

    for i in range(1, n * n + 1):
        answer[x][y] = i

        if d == 0:
            if y + 1 == n or answer[x][y + 1] != 0:
                d = 1
                x += 1
            else:
                y += 1

        elif d == 1:
            if x + 1 == n or answer[x + 1][y] != 0:
                d = 2
                y -= 1
            else:
                x += 1

        elif d == 2:
            if y == 0 or answer[x][y - 1] != 0:
                d = 3
                x -= 1
            else:
                y -= 1

        elif d == 3:
            if x == 0 or answer[x - 1][y] != 0:
                d = 0
                y += 1
            else:
                x -= 1

    return answer