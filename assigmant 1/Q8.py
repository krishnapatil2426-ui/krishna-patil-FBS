# #Write a program to convert days into years, weeks and days

days = int(input('enter number of days:'))

year= days // 356
remaining_days = days % 356

weeks= days // 7
remaining_days = days % 7

print('year:',year)
print('weeks:',weeks)
print('days:',days)