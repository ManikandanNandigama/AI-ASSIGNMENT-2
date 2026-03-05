import random

captcha = random.randint(1000, 9999)

print("CAPTCHA:", captcha)

user = int(input("Enter the CAPTCHA: "))

if user == captcha:
    print("Verification Successful")
else:
    print("Verification Failed")