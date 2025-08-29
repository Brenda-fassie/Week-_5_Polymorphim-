# Parent class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    
    def device_info(self):
        return f"{self.brand} {self.model}"


# Child class (inheritance from Device)
class Smartphone(Device):
    def __init__(self, brand, model, storage, battery):
        super().__init__(brand, model)  # initialize parent attributes
        self.__storage = storage   # private attribute (encapsulation)
        self.battery = battery
    
    # Getter (accessing private attribute)
    def get_storage(self):
        return self.__storage
    
    # Setter (updating private attribute safely)
    def upgrade_storage(self, new_storage):
        if new_storage > self.__storage:
            self.__storage = new_storage
            print(f"Storage upgraded to {self.__storage}GB")
        else:
            print("Upgrade must be to a larger storage size.")
    
    # Method specific to Smartphone
    def charge(self):
        print(f"Charging {self.device_info()}... Battery at {self.battery}%.")


# Creating objects
phone1 = Smartphone("Samsung", "Galaxy S25", 256, 80)
phone2 = Smartphone("Apple", "iPhone 16", 128, 50)

# Using methods
print(phone1.device_info())  
phone1.charge()
print("Current storage:", phone1.get_storage())
phone1.upgrade_storage(512)
