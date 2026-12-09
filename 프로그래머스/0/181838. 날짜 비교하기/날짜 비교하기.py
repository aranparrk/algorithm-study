from datetime import date

def solution(date1, date2):
    start = date(date1[0], date1[1], date1[2])
    end = date(date2[0], date2[1], date2[2])
    
    if start < end:
        return 1
    else :
        return 0
    