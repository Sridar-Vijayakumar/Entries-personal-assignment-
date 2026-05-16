def is_palindrome(s):
    # Keep only letters and digits, convert to lowercase
    cleaned = ''.join(char.lower() for char in s if char.isalnum())
    
    # Check if string is same forwards and backwards
    return cleaned == cleaned[::-1]

# Example test cases
print(is_palindrome("A man a plan a canal Panama"))  
print(is_palindrome("racecar"))                      
print(is_palindrome("Hello"))                        
print(is_palindrome("No lemon, no melon"))           
print(is_palindrome(""))                             