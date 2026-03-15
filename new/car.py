class Car:
    def __init__(self, model, make, year, for_Sale, color):
        self.model=model
        self.make = make
        self.year = year
        self.for_Sales = for_Sale
        self.color = color

    def drive(self):
        print(f"You drive the {self.color} {self.model} {self.make} to work")


    def stop(self):
        print(f"You stop the {self.color} {self.model} {self.make} at home")

    def describe(self):
        print(f"{self.year} {self.color} {self.model} {self.make}")