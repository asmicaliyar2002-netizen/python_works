def palindrome(word):
    rev = word[::-1]
    if rev == word:
        print("palindrome")
    else:
        print("not palindrome")
palindrome("madam")