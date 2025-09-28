def LRS_Length(x: str):
    m = len(x)
    c = [[0] * (m + 1) for _ in range(m + 1)]
    b = [[""] * m for _ in range(m)]

    for i in range(1, m + 1):
        for j in range(1, m + 1):
            if x[i - 1] == x[j - 1] and i != j:
                c[i][j] = c[i - 1][j - 1] + 1
                b[i - 1][j - 1] = "d"
            elif c[i - 1][j] >= c[i][j - 1]:
                c[i][j] = c[i - 1][j]
                b[i - 1][j - 1] = "u"
            else:
                c[i][j] = c[i][j - 1]
                b[i - 1][j - 1] = "h"

    return c[m][m], b


def Print_LRS(b, x, i, j):
    if i == 0 or j == 0:
        return ""
    if b[i - 1][j - 1] == "d":
        return Print_LRS(b, x, i - 1, j - 1) + x[i - 1]
    elif b[i - 1][j - 1] == "u":
        return Print_LRS(b, x, i - 1, j)
    else:
        return Print_LRS(b, x, i, j - 1)


# Example usage
X = "AABEBCDD"
length, b = LRS_Length(X)
print("LRS Length:", length)
print("LRS:", Print_LRS(b, X, len(X), len(X)))
