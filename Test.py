# Ascending Order of Three Numbers
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a <= b and b <= c:
    print(a, b, c)
elif a <= c and c <= b:
    print(a, c, b)
elif b <= a and a <= c:
    print(b, a, c)
elif b <= c and c <= a:
    print(b, c, a)
elif c <= a and a <= b:
    print(c, a, b)
else:
    print(c, b, a)


# Character Classification
ch = input("Enter a character: ")
if len(ch)==1: 
    if 'A' <= ch <= 'Z':
        print(ch," is Uppercase alphabet")
    elif 'a' <= ch <= 'z':
        print(ch, "is Lowercase alphabet")
    elif '0' <= ch <= '9':
        print(ch,"is Digit")
    elif ch == ' ':
        print(ch,"is White space")
    else:
        print(ch,"is Special character")
else:
    print("Enter a Single character")

# String Palindrome
word = input("Enter a word: ").lower()
if word == word[::-1]:
    print(word, " is Palindrome")
else:
    print(word, " is not a Palindrome")
