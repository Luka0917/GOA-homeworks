# https://www.codewars.com/kata/5420fc9bb5b2c7fd57000004/train/python

def highest_rank(arr):
    total_count = 0
    biggest = arr[0]
    for i in arr:
        num_count = arr.count(i)
        if num_count > total_count:
            total_count = num_count
            biggest = i
        if num_count == total_count:
            if i > biggest:
                biggest = i
    return biggest

# https://www.codewars.com/kata/5f7c38eb54307c002a2b8cc8/train/python

def remove_parentheses(st):
    result = ""
    counter = 0
    for char in st:
        if char == "(":
            counter += 1
        elif char == ")":
            counter -= 1
        elif counter == 0:
            result += char
    return result

# https://www.codewars.com/kata/51b62bf6a9c58071c600001b/train/python

def solution(n):
    roman_numbers = [
        "M", "CM", "D", "CD", "C", "XC", "L",
        "XL", "X", "IX", "V", "IV", "I"
    ]
    decimal_numbers = [
        1000, 900, 500, 400, 100, 90, 50,
        40, 10, 9, 5, 4, 1
    ]
    result = ""
    for i in range(len(roman_numbers)):
        while n >= decimal_numbers[i]:
            result += roman_numbers[i]
            n -= decimal_numbers[i]
    return result