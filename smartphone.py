# Activity 1: Design Your Own Class
# Class representing a Smartphone

# Base class
class Smartphone:
    def __init__(self, brand, model, battery_percent):
        self.brand = brand
        self.model = model
        self.__battery_percent = battery_percent  # private attribute

    def show_info(self):
        print(f"{self.brand} {self.model} | Battery: {self.__battery_percent}%")

    def charge(self, amount):
        self.__battery_percent += amount
        if self.__battery_percent > 100:
            self.__battery_percent = 100
        print(f"Battery charged to {self.__battery_percent}%")

    def get_battery(self):
        return self.__battery_percent

# Inherited class (demonstrates polymorphism)
class GamingPhone(Smartphone):
    def __init__(self, brand, model, battery_percent, rgb_lights):
        super().__init__(brand, model, battery_percent)
        self.rgb_lights = rgb_lights

    # Overriding method
    def show_info(self):
        super().show_info()
        print(f"RGB Lights: {'On' if self.rgb_lights else 'Off'}")

# Example usage
if __name__ == "__main__":
    phone1 = Smartphone("Samsung", "A54", 50)
    phone2 = GamingPhone("Asus", "ROG Phone 6", 70, True)

    phone1.show_info()
    phone1.charge(30)

    phone2.show_info()
