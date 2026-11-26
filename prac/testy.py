def is_palindrome(text):
    mid = len(text)//2

    if len(text) % 2 != 0:
        return text[mid:] == text[mid::-1]
    else:
        return text[mid:] == text[mid-1::-1]



matrix = [
    [2, 4, 6, 8],
    [10, 12, 14, 16],
    [18, 20, 22, 24],
    [26, 28, 30, 32]
]

def boundary_traversal(matrix):
    if not matrix:
        return []
    result = []
    top = 0
    right = len(matrix[0]) - 1
    bottom = len(matrix) -1
    left = 0
    for i in range(top,len(matrix[0]) - 1):
        result.append(matrix[top][i])
    for j in range(top, bottom + 1):
        result.append(matrix[j][right])
    if top != bottom:
        for k in range(right - 1,left - 1, -1):
            result.append(matrix[bottom][k])
    if left != right:
        for l in range(bottom - 1, top, -1):
            result.append(matrix[l][left])
            
    return result






def boundary_traversal_anti(matrix):
    if not matrix:
        return []
    result = []
    top = 0
    right = len(matrix[0]) - 1
    bottom = len(matrix) - 1
    left = 0
    for i in range(top,len(matrix)):
        result.append(matrix[i][left])
    if top != bottom:
        for j in range(left, right + 1):
            result.append(matrix[bottom][j])
    if left != right:
        for k in range(bottom - 1, top - 1, -1):
            result.append(matrix[k][right])
    if top != bottom:
        for l in range(right - 1, left, -1):
            result.append(matrix[top][l])
            
    return result




print(boundary_traversal_anti(matrix = [
    [1,  2,  3,  4, 5]
]))























"""
Lara: 6
Sodiq: 7
Samkel: 6
Nifemi: 6
Favour: 5
Gabby: 6
Zainab: 5
1 Samuel: 7
Nonso: 6
Prescious: 7
Chibuzor: 8
Blessing: 5
"""