def solution(arr):
    length1 = len(arr)     # 행
    length2 = len(arr[0])  # 열

    if length1 > length2:
        for i in arr:
            for _ in range(length1 - length2):
                i.append(0)
    elif length2 > length1:
        for _ in range(length2 - length1):
            new_row = []
            for _ in range(length2):
                new_row.append(0)
            arr.append(new_row)

    return arr