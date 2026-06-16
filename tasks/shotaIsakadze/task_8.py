# 1 ამოცანა
# # შექმენი კლასი BankAccount, რომელსაც ექნება:
# # დახურული ატრიბუტები: __balance, __owner.
# # მეთოდი deposit(amount) – თანხის დამატება.
# # მეთოდი withdraw(amount) – თანხის გამოტანა (არ უნდა გადავიდეს მინუსში).
# # მეთოდი get_balance() – მხოლოდ წაკითხვისთვის.
# # დაწერე კოდი ისე, რომ მომხმარებელს პირდაპირ __balance-ზე წვდომა არ ჰქონდეს.

# class bankAccount:
#     def __init__(self, balance, owner):
#         self.__balance = balance
#         self.__owner = owner

#     def deposit(self, amount):
#         self.__balance +=amount

#     def withdrawal(self, amount):
#         if amount <=self.__balance:
#             self.__balance -=amount
#         else: print("არასაკმარისი თანხა")
#     def get_balance(self):
#         return self.__balance

# account = bankAccount(1000, "shota")
# print(account.get_balance())

# account.deposit(500)
# print(account.get_balance())

# account.withdrawal(300)
# print(account.get_balance())




# #2 ამოცანა 
# # შექმენი კლასი ShoppingCart, რომელსაც ექნება:
# # ატრიბუტი items (სიაში პროდუქტების რაოდენობა).
# # __len__() დააბრუნებს პროდუქტების რაოდენობას.
# # __eq__() ორი კალათის შედარება – აბრუნებს True, თუ რაოდენობა ტოლია.
# # გააკეთე 2 კალათა და შეადარე.
# # გააკეთე 3 კალათა და შეადარე.
# # გააკეთე 4 კალათა და შეადარე.

# class shoppingCart:
#     def __init__(self, items):
#         self.items = items

#     def __len__(self):
#         return len(self.items)
    
#     def __eq__(self, other):
#         return len(self) == len(other)
    
# cart1 = shoppingCart(["vashli","banani"])
# cart2 = shoppingCart(["puri"])
# cart3 = shoppingCart(["shokoladi","nayini"])

# print(cart1 == cart2)
# print(cart1 == cart3)




# #3 ამოცანა
# # გამოიყენე @dataclass მოდული კლასის Book შესაქმნელად:
# # ველები: title, author, year.
# # დაამატე მეთოდი is_classic() → აბრუნებს True, თუ წელი < 1970.
# # შექმენი რამდენიმე წიგნი და შეამოწმე ფუნქცია.

# from dataclasses import dataclass
# @dataclass
# class book:
#     title: str
#     author: str
#     year: int

#     def classic(self):
#         return self.year < 1970
    
# book1 = book("harry potter", "JK rowling", 1997)
# book2 = book("vefkhistkaosani", "shota rustaveli", 1135)

# print(book1.classic())
# print(book2.classic())


# #4 ამოცანა
# # შექმენი კლასი Person, რომელსაც ექნება __del__() მეთოდი, რომელიც ბეჭდავს "Person removed" როცა ობიექტი წაიშლება.
# # შექმენი ობიექტი, შემდეგ წაშალე del-ით და ნახე როგორ რეაგირებს garbage collector.

# class person:
#     def __init__(self, name):
#         self.name = name
#     def __del__(self):
#         print("removed")

# person1 = person("shota")

# del person1


# # #ამოცანა 5
# # შექმენი კლასი Temperature, რომელსაც ექნება:
# # დახურული ატრიბუტი __celsius.
# # get და set property °C-სთვის.
# # fahrenheit property (read-only), რომელიც აბრუნებს °F.
# # შექმენი ობიექტი, შეცვალე °C და შეამოწმე °F ავტომატურად იცვლება თუ არა.
# class temperature:
#     def __init__(self, celsius):
#         self.__celsius = celsius

#     @property
#     def celsius(self):
#         return self.__celsius
    
#     @celsius.setter
#     def celsius(self, value):
#         self.__celsius = value

#     @property
#     def farenheit(self):
#         return (self.__celsius * 1.8) + 32

# temp = temperature(25) 
# print(temp.celsius)
# print(temp.farenheit)

# temp.celsius = 35
# print(temp.celsius)
# print(temp.farenheit)







# # #ამოცანა 6
# # შექმენი კლასი CustomList, რომელიც:
# # ინახავს ელემენტებს.
# # __getitem__() – აბრუნებს ელემენტს ინდექსით.
# # __setitem__() – ცვლის ელემენტს.
# # __iter__() – Iterable უნდა იყოს.
# # გამოიყენე for ციკლში შენი CustomList.
# class CustomList:
#     def __init__(self, items):
#         self.items = items
#     def __getitem__(self, index):
#         return self.items[index]
#     def __setitem__(self, index, value):
#         self.items[index] = value
#     def __iter__(self):
#         return iter(self.items)


# my_list = CustomList([10, 20, 30, 40])
# print(my_list[1])
# my_list[1] = 25
# print(my_list[1])

# for item in my_list:
#     print(item)


# # ამოცანა 7
# # შექმენი კლასი Refrigerator, რომელსაც ექნება:
# # ატრიბუტი items (სია).
# # __contains__() – აბრუნებს True, თუ პროდუქტი მაცივარშია ("milk" in fridge).
# # __str__() – "Fridge with N items".
# # __del__() – "Fridge unplugged!".
# # დაამატე პროდუქტები, შეამოწმე "milk" in fridge, დაბეჭდე ობიექტი და ბოლოს წაშალე.

# class Refrigerator:
#     def __init__(self, items):
#         self.items = items

#     def __contains__(self, item):
#         return item in self.items

#     def __str__(self):
#         return f"Fridge with {len(self.items)} items"

#     def __del__(self):
#         print("Fridge unplugged!")

# fridge = Refrigerator(["milk", "eggs", "cheese", "juice"])
# print("milk" in fridge)
# print(fridge)

# del fridge




# ამოცანა 8
# შექმენი კლასი FunnyCalculator, რომელსაც ექნება:
# __add__() – აბრუნებს "Why are you adding numbers? Just buy a calculator".
# __mul__() – აბრუნებს "Multiplication is too mainstream...".
# __truediv__() – თუ გაყოფ 0-ზე, ბეჭდავს "ZeroDivisionError? Nah, let’s just say infinity"
# __str__() – "I’m the funniest calculator in Python!".
# ცადე calc + 5, calc * 2, 10 / calc და ნახე რა მოხდება.


class funnyCalculator:
    def __add__(self, other):
        return "Why are you adding numbers? Just buy a calculator"
    
    def __mul__(self, other):
        return "Multiplication is too mainstream..."
    
    def __truediv__(self, other):
        if other == 0:
            return "ZeroDivisionError? Nah, let's just say infinity"
        return "Division completed"

    def __rtruediv__(self, other):
        return "Why are you dividing by a funny calculator?"

    def __str__(self):
        return "I'm the funniest calculator in Python!"
    
calc = funnyCalculator()

print(calc + 5)
print(calc * 2)
print(10 / calc)
print(calc)