# Parent class
class Device:
    def __init__(self, brand, model, battery_capacity):
        self.brand = brand
        self.model = model
        self._battery_capacity = battery_capacity  # encapsulated attribute
        self._battery_level = 100  # starts fully charged

    def charge(self):
        self._battery_level = 100
        print(f"{self.model} is now fully charged!")

    def use_battery(self, amount):
        if self._battery_level - amount >= 0:
            self._battery_level -= amount
        else:
            self._battery_level = 0
        print(f"{self.model} battery level: {self._battery_level}%")

    def device_info(self):
        return f"{self.brand} {self.model} - Battery: {self._battery_level}%"

# Child class (Inheritance + Polymorphism)
class Smartphone(Device):
    def __init__(self, brand, model, battery_capacity, os, storage):
        super().__init__(brand, model, battery_capacity)
        self.os = os
        self.storage = storage
        self.apps = []

    def install_app(self, app_name):
        self.apps.append(app_name)
        print(f"{app_name} installed on {self.model}.")

    def device_info(self):  # polymorphism (override method)
        return f"{self.brand} {self.model} ({self.os}) - Storage: {self.storage}GB, Battery: {self._battery_level}%"


# Another Child class
class Tablet(Device):
    def __init__(self, brand, model, battery_capacity, screen_size):
        super().__init__(brand, model, battery_capacity)
        self.screen_size = screen_size

    def device_info(self):  # polymorphism
        return f"{self.brand} {self.model} (Tablet) - Screen: {self.screen_size} inches, Battery: {self._battery_level}%"

# Example usage
phone = Smartphone("Samsung", "Galaxy S24", 5000, "Android", 256)
tablet = Tablet("Apple", "iPad Pro", 10000, 12.9)

phone.install_app("WhatsApp")
phone.use_battery(30)

print(phone.device_info())
print(tablet.device_info())
