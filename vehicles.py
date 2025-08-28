class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model     
    
    def display_info(self):
        print(f"Vehicle: {self.brand} {self.model}")
class Car(Vehicle):
    def __init__(self, brand, model, color, speed):
        super().__init__(brand, model)
        self.color = color
        self.__speed = speed
    
    def show_details(self):
        print(f"Car: {self.brand} {self.model}, Color: {self.color}, Speed: {self.__speed} km/h")
    
    def display_info(self):
        print(f"This is a car is {self.brand} {self.model}")



car1 = Car("Toyota", "Corolla", "Red", 120)
car2 = Car("Honda", "Civic", "Blue", 150)

    
car1.show_details()
car2.show_details()

# activity 2 

car1.display_info()
car2.display_info()