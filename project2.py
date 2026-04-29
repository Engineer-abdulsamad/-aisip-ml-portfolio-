# A PROGRAM DESIGNATED TO CLASSIFY COUNTRIES BASED ON GDP PER CAPITAL AS LOW, MEDIUM OR HIGH INCOME
Country_name = input('Enter name of country: ').upper()
try:
    Country_GDP = float(input('Enter country GDP: '))
except:
    print('Enter only number')
    exit()
if Country_GDP <= 1000:
    print(Country_name, 'GDP is', 'LOW')
elif Country_GDP == 1000:
    print(Country_name, 'GDP is', 'MEDIUM')
else:
    print(Country_name, 'GDP is', 'HIGH')

