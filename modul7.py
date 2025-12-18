import os

os.system('cls')

# 1. Deklarera ditt eget dictionary "car " med information om en bil 

print("\n#1\n")

car1 = {
    "brand": "BMW",
    "chassis": "F80",
    "model": "M3 CS",
    "year": 2019,
    "mileage": "5000 km"
    }

print(f'{car1}')

# 2. Skriv ut all data i din bil med print(car['nyckel']).

print("\n#2\n")

for key, value in car1.items():
    print(f'{value}')
    

# 3. Går det att göra flera dictionaries i en cars? Försök att “nästla” dictionaries i en cars så du kan ha flera bilar

print("\n#3\n")

cars = [
    {
        "brand": "BMW",
        "chassis": "E36",
        "model": "325i",
        "space": ""
    },
    {
        "brand": "Audi",
        "chassis": "B8",
        "model": "A5",
        "space": ""
    },
    {
        "brand": "BMW",
        "chassis": "E71",
        "model": "X6 XDrive35i",
        "space": ""
    },
    {
        "brand": "Volvo",
        "chassis": "944",
        "model": "940 Turbo",
        "space": ""
    }   
]

print(f'{cars}')

# 4. Skriv ut samtliga bilar på ett snyggt sätt

print("\n#4\n")

count2 = 1

for car in cars:
    print(f'{count2}.')
    for key, value in car.items():
        print(f'{value}')
    count2 += 1

# 5. Gör så man kan lägga till bil

print("\n#5\n")

carbrand = input("Skriv in bilmärket på bilen du vill lägga till tex(BMW):")
carchassis = input("Skriv in chassinamnet på bilen du vill lägga till tex(F90):")
carmodel = input("Skriv in modellnamnet på bilen du vill lägga till tex(M5 CS):")

cars.append({
        "brand": carbrand,
        "chassis": carchassis,
        "model": carmodel,
        "space": ""
    })

input("Tryck enter för att bekräfta och visa lista  ")

count3 = 1

for car in cars:
    print(f'{count3}.')
    for key, value in car.items():
        print(f'{value}')
    count3 += 1

# 6. Gör så man kan ta bort bil

print("\n#6\n")

removecar = input("Skriv in nummret i ordning för den bilen du vill ta bort:")

removecar =- 1

cars.pop(removecar)

input("Tryck enter för att bekräfta och visa lista  ")

count1 = 1

for car in cars:
    print(f'{count1}.')
    for key, value in car.items():
        print(f'{value}')
    count1 += 1

# 7. Gör så man kan ändra bil

print("\n#7\n")

updatecar1 = int(input("Välj respektive nummret för bilen du vill du ändra chassigeneration på: "))

updatecar2 = input("Vad vill du ändra chassigenerationen till?:")

updatecar1 -= 1

cars[updatecar1]["chassis"] = updatecar2

count4 = 1

input("Tryck enter för att bekräfta och visa lista  ")

for car in cars:
    print(f'{count4}.')
    for key, value in car.items():
        print(f'{value}')
    count4 += 1

# 8. ÖVERKURS: Kan du göra dictionaries i dictionaries (nästlade dictionaries)? Vad är fördelen/nackdelen jämfört med i en cars?