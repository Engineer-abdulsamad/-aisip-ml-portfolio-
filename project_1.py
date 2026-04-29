# A CODE DESIGNATED TO CALCULATE THE EXCHANGE RATE BETWEEN NIGERIAN NAIRA (NGN), GHANA CEDI (GHS)AND KENYAN SHILLING (KES)

# SET EXCHANGE RATE

GHS_TO_NGN = 100
KES_TO_NGN = 12

# FETCH FOR DETAILS
amount = float(input('Enter amount: '))
from_currency = input('From currency (NGN, GHS, KES): ').upper()
to_currency = input('To currency (NGN, GHS, KES): ').upper()

# CONVERT TO BASELINE (NGN)
if from_currency == 'GHS':
    ngn = amount * 100
elif from_currency == 'KES':
    ngn = amount * 12
elif from_currency == 'NGN':
    ngn = amount
else:
    print('Invalid source currency')
    exit()

# CONVERT TO REQUESTED CURRENCY
if to_currency == 'GHS':
    result = ngn / GHS_TO_NGN
elif to_currency == 'KES':
    result = ngn / KES_TO_NGN
elif to_currency == 'NGN':
    result = ngn
else:
    print('Invalid target currency')
    exit()
print('Converted amount:', result)