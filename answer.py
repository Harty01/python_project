#menu = {"Latte": 4.50}
#items = {"Cocoa", "Cocoa", "Vanilla"}
#print(items)
#print(len(items))
#my_tray = {"Cinnamon", "Cocoa", "Vanilla"}
#assistant_tray = {"Cocoa", "Nutmeg"}
#unique_to_me = {}
#unique_to_me = my_tray - assistant_tray
#print(unique_to_me)

dict_age={"bashi":12,"ruki":22,"badnus":45,"madam":34}
new_dict={name.upper():age+2 for name,age in dict_age.items()}
print(new_dict)
key_dict={name.upper():age for name,age in dict_age.items()}
print(key_dict)
stock = {"cups": 100, "lids": 150}
double_stock = {item: count * 2 for item, count in stock.items()}
print(double_stock)
messy_names = ["LATTE", "latte", "espresso", "latte"]
unique_clean = {name.lower() for name in messy_names}
print(unique_clean)


class CardboardCup:
    def __init__(self, capacity):
        self.capacity_ounces = capacity
        self.contents_ounces = 0.0
        
    def fill(self, ounces):
        self.ounces=ounces
        # Modify the attribute in-place using addition assignment
        self.contents_ounces += ounces
        print(f"Filled cup with {ounces} ounces of coffee.")

my_cup = CardboardCup(12.0)
my_cup.fill(8.0)
print(my_cup)
