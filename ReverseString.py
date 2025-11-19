def rev_str(s):
    if len(s) == 1:
        return s
    return rev_str(s[1:]) + s[0]
S =input()
print(rev_str(S))