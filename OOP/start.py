# class Staff:
#     def __init__(self, name , shift):
#         self.name = name
#         self.shift = shift
        

#     def start_work(self):
#         print(f"{self.name} starts work in the {self.shift} shift")

#     def work(self):
#         print(f"{self.name} is working")

# class Waiter(Staff):
#     def take_orders(self):
#         print(f"{self.name} is taking an order")

#     def work(self):
#         self.take_orders()

# class Chef(Staff):
#     def cook_food(self):
#         print(f"{self.name} is cooking food")

#     def work(self):
#         self.cook_food()


# raj = Waiter("raj", "morning")
# simi = Chef("simi", "night")

# # raj.start_work()
# # raj.take_orders()

# # simi.start_work()
# # simi.cook_food()

# raj.work()
# simi.work()

from abc import ABC, abstractmethod

class Staff(ABC):
    def start_work(self):
        print("staff started working")

    @abstractmethod
    def experience(self):
        pass

class  Waiter(Staff):
    def take_orders(self):
        print("taking orders")

    def experience(self):
        return "2 years of serving customers"
    
raj = Waiter()
raj.start_work()
raj.take_orders()
