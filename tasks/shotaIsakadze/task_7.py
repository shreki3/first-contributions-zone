import requests




# #1 SQL დავალება
# გამოიტანე ProductName, CategoryID, Unit, Price ცხრილი- პროდუქტები
# სადაც ფასი მოთავსებული 18-სა და 25-ს შორის
# დაალაგე კლებადობით ფასის მიხედვით

# select 
#     p.productName
#     ,p.categoryId
#     ,p.unit
#     ,p.price
# from
#     products p
# where
#     p.price between 18 and 25
# order by p.price desc;




# #2 SQL დავალება2
# გამოიტანე ყველა ველი, სადაც რაოდენობა ტოლია 15-ის ან 12-ის
# დაალაგე ზრდადობით
# ცხრილი - “OrderDetails”

# select 
#     o.* 
# from
#     orderdetails o
# where
#     o.quantity in (12,15)
# order by o.quantity asc





# #3 მოცემულია JSON მასივი:
# products = [
# {"id": 1, "price": 50},
# {"id": 2, "price": 200},
# {"id": 3, "price": 150}
# ]
# # ამოიღე მხოლოდ ის პროდუქტები, რომელთა ფასი 100-ზე მეტია.

# for product in products:
#     if product["price"] > 199:
#         print(product)





# #4 მოცემულია რთული JSON:
# data = {
#     "company": {
#         "departments": [
#             {"name": "IT", "employees": [{"name": "Ana"}, {"name": "Beka"}]},
#             {"name": "HR", "employees": [{"name": "Nino"}]}
#         ]
#     }
# }
# # ამოიღე ყველა თანამშრომლის სახელი
# for department in data["company"]["departments"]:
#     for employee in department["employees"]:
#         print(employee["name"])





# #5 მოცემულია სტუდენტების სია:
# students = [
#     {"name": "Ana", "grades": [90, 80, 95]},
#     {"name": "Beka", "grades": [70, 85, 88]},
#     {"name": "Nino", "grades": [100, 95, 99]}
# ]
# # იპოვე სტუდენტი, რომელსაც აქვს საშუალო ქულის მიხედვით საუკეთესო შედეგი.
# best_student = ""
# best_average = 0

# for student in students:
#     average = sum(student["grades"]) / len(student["grades"])

#     if average > best_average:
#         best_average = average
#         best_student = student["name"]

# print(f"best student is {best_student}, with avg score {best_average}")





# #6 მოცემულია კომპანიების სია:
# data = {
#     "companies": [
#         {
#             "name": "TechCorp",
#             "employees": [
#                 {"name": "Ana", "salary": 3000},
#                 {"name": "Beka", "salary": 4500}
#             ]
#         },
#         {
#             "name": "SoftPlus",
#             "employees": [
#                 {"name": "Nino", "salary": 5000},
#                 {"name": "Giorgi", "salary": 2500}
#             ]
#         }
#     ]
# }

# # იპოვე ყველა თანამშრომელი, რომლის ხელფასი მეტია 4000-ზე და დაბეჭდე
# # მათი სახელები + კომპანიის სახელი.

# for company in data["companies"]:
#     for employee in company["employees"]:
#         if employee["salary"] > 4000:
#             print(employee["name"],"_____", company["name"])






# #7 გააგზავნე GET მოთხოვნა https://jsonplaceholder.typicode.com/users და
# #დაბეჭდე პირველი მომხმარებლის სახელი.

# response = requests.get("https://jsonplaceholder.typicode.com/users")
# users = response.json()
# print(users[0]["name"])





# #8 გააგზავნე POST მოთხოვნა https://jsonplaceholder.typicode.com/posts და
# # შექმენი ახალი პოსტი შემდეგი მონაცემებით:
# # {"title": "Test", "body": "Hello World", "userId": 5}

# data = {
#     "title": "test",
#     "body": "hello world",
#     "userId": 5
# }
# response = requests.post("https://jsonplaceholder.typicode.com/posts", json = data)
# print(response.json())



# #9 წამოიღე ყველა TODO task და დაბეჭდე მხოლოდ ის, სადაც "completed": False -
# #https://jsonplaceholder.typicode.com/todos

# response = requests.get("https://jsonplaceholder.typicode.com/todos")
# todos = response.json()

# count = 0

# for todo in todos:
#     if todo["completed"] == False:
#         print(todo["title"])
#         count +=1

# print(f"uncompleted tasks: {count}")


# #10 ამოიღე ყველა პოსტი https://jsonplaceholder.typicode.com/posts, შემდეგ
# #იპოვე ავტორის სახელი (users API-დან) და დაბეჭდე:
# #"Post Title – Author Name"
# #გამოიტანე მხოლოდ პირველი 5

# posts = requests.get("https://jsonplaceholder.typicode.com/posts").json()
# users = requests.get("https://jsonplaceholder.typicode.com/users").json()

# for post in posts[:5]:
#     for user in users:
#         if user["id"] == post["userId"]:
#             print(f"{post['title']} -- {user['name']}")
#             break