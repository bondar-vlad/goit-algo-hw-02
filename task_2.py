from collections import deque

def is_palindrome(string: str) -> bool:
    chars = deque(string.lower().replace(" ", ""))
    while (len(chars) > 1):
        if (chars.pop() != chars.popleft()):
            return False
        
    return True

print(is_palindrome(input()))