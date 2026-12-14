min_width = 3
max_width = 5
min_length = 5
max_length = 15

panel_bands = [
    (40, 20, 8),
    (30, 16, 6.4),
    (22, 12, 4.5),
    (15, 8, 3),
]

panel_price = 195
inverter_price = 1200
small_installation_price = 2300
large_installation_price = 4200

while True:
    name = input("Please enter the customer's name: ").strip()
    if name == "":
        print("The name cannot be left blank")
        continue
    if not name.replace("-", "").replace("'", "").replace(" ", "").isalpha():
        print("The name can only contain letters")
        continue
    break

while True:
    address = input("Please enter the customer's address: ").strip()
    if address == "":
        print("The address cannot be left blank")
        continue
    break

while True:
    try:
        length = float(input("Enter the length of the roof in metres (" + str(min_length) + " to " + str(max_length) + "): "))
    except ValueError:
        print("Please enter the length as a number")
        continue
    if not min_length <= length <= max_length:
        print("The length must be between " + str(min_length) + " and " + str(max_length) + " metres")
        continue
    break

while True:
    try:
        width = float(input("Enter the width of the roof in metres (" + str(min_width) + " to " + str(max_width) + "): "))
    except ValueError:
        print("Please enter the width as a number")
        continue
    if not min_width <= width <= max_width:
        print("The width must be between " + str(min_width) + " and " + str(max_width) + " metres")
        continue
    break

area = length * width

for band in panel_bands:
    if area >= band[0]:
        number_of_panels = band[1]
        power_output = band[2]
        break

if number_of_panels <= 12:
    installation_price = small_installation_price
else:
    installation_price = large_installation_price

components = [
    ("Solar panels (" + str(number_of_panels) + " x £" + str(panel_price) + ")", number_of_panels * panel_price),
    ("Inverter", inverter_price),
]

total = 0
for item in components:
    total = total + item[1]
total = total + installation_price

quotation = []
quotation.append("SOLAR PANEL QUOTATION")
quotation.append("----------------------------------------")
quotation.append("Name: " + name)
quotation.append("Address: " + address)
quotation.append("Roof size: " + format(length, ".2f") + "m x " + format(width, ".2f") + "m = " + format(area, ".2f") + " square metres")
quotation.append("Number of panels: " + str(number_of_panels))
quotation.append("Maximum power output: " + str(power_output) + "kW")
quotation.append("----------------------------------------")
for item in components:
    quotation.append(item[0] + ": £" + format(item[1], ".2f"))
quotation.append("Installation: £" + format(installation_price, ".2f"))
quotation.append("----------------------------------------")
quotation.append("Total cost: £" + format(total, ".2f"))

print("\n")
for line in quotation:
    print(line)

file_name = "quotation_" + name.replace(" ", "_") + ".txt"
with open(file_name, "w") as file:
    for line in quotation:
        file.write(line + "\n")

print("\n")
print("The quotation has been saved to " + file_name)
