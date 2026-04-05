

s = "A man, a plan, a canal: Panama"


##we go through the loop skippping the numeriacla vlaues
## be sure to - from rigth and add to left

def is_palindrome(s: str) -> bool:
    l = 0
    r = len(s) - 1
    while l < r:
        while l < r and not s[l].isalnum():
            l +=1
        while l < r and not s[l].isalnum():
            r -= 1
        if s[l].lower() != s[r].lower():
            return False
        l +=1
        r -= 1
    return True

