# https://www.codewars.com/kata/56a5d994ac971f1ac500003e/train/python

def longest_consec(strarr, k):
    if len(strarr) == 0 or k <= 0 or k > len(strarr): return ""
    result = ""
    for i in range(len(strarr) - k + 1):
        current = ""
        for x in range(i, i + k):
            current = current + strarr[x]
        if len(current) > len(result):
            result = current
    return result

# https://www.codewars.com/kata/556deca17c58da83c00002db/train/python

def tribonacci(signature, n):
    if n == 0: return []
    if n == 1: return signature[:1]
    if n == 2: return signature[:2]
    result = signature
    for i in range(3, n):
        result.append(sum(signature[i-3:i]))
    return result

# https://www.codewars.com/kata/595b3f0ad26b2d817400002a/train/python

def grille(message, code):
    binary = bin(code)[2:][-len(message):].zfill(len(message))
    result = ""
    for i in range(len(message)):
        if binary[i] == "1":
            result += message[i]
    return result

# https://www.codewars.com/kata/54f9f4d7c41722304e000bbb/train/python

def first_dup(s):
    for i in range(len(s)):
        for j in range(i + 1, len(s)):
            if s[i] == s[j]:
                return s[i]
    return None