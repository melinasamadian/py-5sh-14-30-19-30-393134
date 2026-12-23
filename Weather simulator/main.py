



from weather import get_weather

from clothing import suggest_clothes

while True:
    command = input("1.show weather 2.exit:")
    match command:
        case "1":
            weather,temperature = get_weather()

            print("-----------------------")

            print("weather:",weather)

            print("temperature:",temperature, "C")

            suggest_clothes(temperature)

            print("-----------------------")

        case "2":
            break

        case _:
            print("invalid choice")