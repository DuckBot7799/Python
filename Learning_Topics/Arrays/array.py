cars = ["Ford", "BMW", "Porsche"]
x = cars[1]

for x in cars:
    print(x)


cars[2] = "Toyota"
print("--------------------------------------------------------")
print(cars[2])


x = len(cars)
print(x)

cars.append("Honda")
print(cars)