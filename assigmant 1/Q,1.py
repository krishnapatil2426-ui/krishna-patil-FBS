#percentage calculation of 5 subjects

E=int(input('enter mark get in english:'))
M= int(input('enter mark get in maths:'))
S=int(input('enter mark get in scince:'))
H=int(input('enter mark get in history:'))
G=int(input('enetr mark get in geography:'))
#percentage 
total_mark = E+M+S+H+G
percentage = (total_mark/500)*100
print(f'percentage:{percentage}%')