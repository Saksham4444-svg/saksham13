password=input('enter your password: ')
step1=len(password)-2
step2=password[0]+'*'*(step1)+password[-1]

print(step2)