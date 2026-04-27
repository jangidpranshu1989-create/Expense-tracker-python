user_details = {}
expenses_list = []
budgets = []
history = []
total_money = 0

name = input("Enter your name: ").lower()
caste = input("Enter your last name & surname: ").lower()
age = int(input("Enter your age: "))
profession = input("Enter your current profession: ").lower()

# Dictionary mein data bhar rahe hain
user_details["name"] = name
user_details["caste"] = caste
user_details["age"] = age
user_details["profession"] = profession

# User se puchna ki profile dekhni hai kya
ask = input("Do you want to see your profile? (yes/no): ").lower()

if ask == "yes":
    print("\n--- YOUR PROFILE ---")
    print(user_details)
else:
    print("Ok, moving to expenses...")
  
def line():
  print("\n-------------------------")
def show_menu():
  line()
  print("1.Add Expense")
  print("2. Budget")
  print("3. total")
  print("4. exit")
  line()

while True:
  show_menu()
  
  choice = input("Enter your choice")
  
  if choice == "1":
    expense = int(input("Enter your expense"))
    expenses_list.append(expense)
  elif choice == "2":
    print(expenses_list)
  elif choice == "3":
    total_money = sum(expenses_list)
    print(f"\nAbhi tak ka total kharcha: {total_money}/-")
  elif choice == "4":
    break