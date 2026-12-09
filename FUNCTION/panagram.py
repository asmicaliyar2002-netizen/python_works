# panagram : a sentence or phrase that uses every letter of the alphabet at least one 

def is_pangram(text):
    alpha = "abcdefghijklmnopqrstuvwxyz"
    for i in alpha:
        if i not in text.lower():
            print("not pangram")
            break
    else:
        print("pangaram")
is_pangram("The quick brown fox jumps over the lazy dog ")