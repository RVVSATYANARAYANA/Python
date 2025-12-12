def reverse(s):
    str = " "
    for i in s:
        str = i + str
    return str
s = "satya"
print(reverse(s))