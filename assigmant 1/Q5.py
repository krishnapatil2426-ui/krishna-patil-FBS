# C.I

P=int(input('enter amount of princple:'))
R=int(input('enter rate of intrest:'))
T=int(input('enter time(year):'))
CI = P * (1 + R/100) ** T-P 
print(f'compunt interst:{CI}')