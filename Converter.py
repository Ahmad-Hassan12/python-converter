def temperatureconverter():
    choose = input("Convert Temperature:\n1. Celsius → Fahrenheit:\n2. Fahrenheit → Celsius:\n3. Celsius → Kelvin:\n4. Kelvin → Celsius:\n5. Fahrenheit → Kelvin:\n6. Kelvin → Fahrenheit:\nChoose (1-6):")
    if choose == "1":
        c = float(input("Enter the Celsius:"))
        cf = (c*1.8)+32
        print(c,"°C"," = ",cf,"°F")
    elif choose == "2":
        f = float(input("Enter the Fahrenheit:"))
        fc = (f-32)*0.555
        print(f,"°F"," = ",fc,"°C")
    elif choose == "3":
        cc = float(input("Enter the Celsius:"))
        ck = (cc+273.15)
        print(cc,"°C"," = ",ck,"°K")
    elif choose == "4":
        k = float(input("Enter the Kelvin:"))
        kc = (k-273.15)
        print(k,"°K"," = ",kc,"°C")
    elif choose == "5":
        ff = float(input("Enter the Fahrenheit:"))
        fk = (ff-32)*0.555+273.15
        print(ff,"°F"" = ",fk,"°K")
    elif choose == "6":
        kk = float(input("Enter the Kelvin:"))
        kf = (kk-273.15)*1.8+32
        print(kk,"°K"," = ",kf,"°F")
    else:
        print("Invalid Choose.")
    

def weightconverter():
    choose = input("Convert Weights:\n1. Kilogram (kg) ↔ Gram (g):\n2. Kilogram (kg) ↔ Pound (lb):\n3. Pound (lb) ↔ Gram (g):\n4. Kilogram (kg) ↔ Ton (metric ton):\n5. Pound (lb) ↔ Ton (metric ton):\nChoose (1-5):")
    if choose == "1":
        kg = float(input("Enter the Kilogram:"))
        kgg = (kg*1000)
        print(kg,"Kg"," = ",kgg,"g")
    elif choose == "2":
        kg2 = float(input("Enter the Kilogram:"))
        lb = (kg2*2.20462)
        print(kg2,"Kg"," = ",lb,"lb")
    elif choose == "3":
        lbs = float(input("Enter the Pounds:"))
        g = (lbs*453.592)
        print(lbs,"lb"," = ",g,"g")
    elif choose == "4":
        kg3 = float(input("Enter the Kilogram:"))
        t = (kg3*1000)
        print(kg3,"Kg"," = ",t,"ton")
    elif choose == "5":
        lbss = float(input("Enter the Pounds:"))
        to = (lbss*2204.62)
        print(lbss,"lb"" = ",to,"ton")
    else:
        print("Invalid Choose.")


def distanceconverter():
    choose = input("Convert Distance:\n1. Kilometer (km) ↔ Meter (m)\n2. Kilometer (km) ↔ Mile (mi)\n3. Kilometer (km) ↔ Yard (yd)\n4. Meter (m) ↔ Mile (mi)\n5. Meter (m) ↔ Yard (yd)\n6. Mile (mi) ↔ Yard (yd)\nChoose (1-6): ")
    if choose == "1":
        km = float(input("Enter the Kilometer: "))
        m = km * 1000
        print(km, "km =", m, "m")
    elif choose == "2":
        km = float(input("Enter the Kilometer: "))
        mi = km * 0.621371
        print(km, "km =", mi, "mi")
    elif choose == "3":
        km = float(input("Enter the Kilometer: "))
        yd = km * 1093.61
        print(km, "km =", yd, "yd")
    elif choose == "4":
        m = float(input("Enter the Meter: "))
        mi = m * 0.000621371
        print(m, "m =", mi, "mi")
    elif choose == "5":
        m = float(input("Enter the Meter: "))
        yd = m * 1.09361
        print(m, "m =", yd, "yd")        
    elif choose == "6":
        mi = float(input("Enter the Mile: "))
        yd = mi * 1760
        print(mi, "mi =", yd, "yd")       
    else:
        print("Invalid Choice.")


def main():
    while True:
        print("- Choose What do you do :-")
        print("1. Temperature converter.")
        print("2. Weight Converter.")
        print("3. Distance Converter.")
        print("4. Exist.")
        chooose = input("Chooose the Option(1-4) : ")

        if chooose == "1":
            temperatureconverter()
        elif chooose == "2":
            weightconverter()
        elif chooose == "3":
            distanceconverter()
        elif chooose == "4":
            print("Exiting the converter. Goodbye!")
            break
        else:
            print("Invalid option! Please choose again.")


main()