def Rain():
    rain = input("Will it rain? ")
    if rain == "yes":
        print("")
        print("Bring a heavy sweater")
        print("Make sure to enjoy the rain too!")
        print("")
        return rain

temperature = int(input("How is it outside, in degrees Celcuis? "))

if temperature >= 21:
    water = Rain()
    print("A button up is recommended, right now unless it rains ")
    print("Jeans, and a thin T-shirt")
    print("Same daily shoes")
  

elif temperature >= 13:
    water = Rain()
    print("A sweater is recommended, as allways at this time")
    print("Jeans, and a regular old T-shirt")
    print("Same daily shoes")

elif temperature >= 7:
    water = Rain()
    print("A sweater is recommended, Today")
    print("Relaxed Jeans, and a thicker T-shirt")
    print("Same daily shoes")

elif temperature >= 3:
    print("A insluated sweater is recommended, Today")
    print("Thick or insulated Jeans, and a thicker T-shirt")
    print("Same daily shoes")








    





