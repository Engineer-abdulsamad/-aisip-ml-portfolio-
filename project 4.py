# A program designated using a dictionary that stores 10 African countries with their capitals and lets a user look up any country.
countries = {
    "Nigeria": "Abuja",
    "Ghana": "Accra",
    "Kenya": "Nairobi",
    "Egypt": "Cairo",
    "South Africa": "Pretoria",
    "Ethiopia": "Addis Ababa",
    "Morocco": "Rabat",
    "Uganda": "Kampala",
    "Tanzania": "Dodoma",
    "Senegal": "Dakar"
}
while True:
    country = input('Enter name of of country: ')
    if country == 'Done':
        break
    elif country in countries:
        print("Capital:", countries[country])
    else:
        print("Country not found")


