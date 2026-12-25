def palindrome(n):
    rev = 0
    temp = n

    while n > 0:
        digit = n % 10
        rev = rev * 10 + digit
        n = n // 10

    if temp == rev:
        print("Palindrome number")
    else:
        print("Not a palindrome number")

n = int(input("Enter a number: "))
palindrome(n)