# These are the names of patients and their associated food orders 
James=["Custard","Gravy"]
Johnson=["Gravy", "Yogurt"]
Richard=["Truffle" , "Donut", "Apple"]
combined =[James + Johnson + Richard]
# target_food is a variable that the food the user is looking for.

target_food = input(str("What quantities of food are you looking for? ")).title()

# Here, I am defining a new function ('food_total') to find the amount of a certain food type needed for all the patients

def food_total(target_food,*args):
  all_names=0
  for food_list in args:
    all_names += food_list.count(target_food)

  return(all_names)
# This counts all of the lists to find the amount of the target_food

# Then, I define request, which returns the frequency of the target_food to the system.
def request(target_food):
    return(food_total(target_food, *combined))

total_amount = request(target_food) # stores request(target_food) in a quick variable.
# Afterwards, this displays the amount of the target food to the user, altering it slightly depending the amount of food.
if total_amount <= 1:
  print(f"You have  {request(target_food)} amount of {target_food}")
else:
  print(f"You have  {request(target_food)} amounts of {target_food}")