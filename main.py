from pyscript import display
#Restaurant Order System (Python Data Types)

#String
restaurant_name = "FormulaWON"
owner_name = "Briana Sy & Mara Fado"

#Integer
year_since = 2025

#Float
tax_rate = 0.08

#Boolean
has_delivery = True
is_dine_in = True
is_takeaway = False

#List
product_name = ["A525" , "AMR25", "SF-25"]
beverages = ["VF-25" , "C45", "MCL39", "F1 W16", "VCARB 02", "RB21", "FW47"]

#Tuple
business_hours = ("12:00 PM", "12:00 AM")

#Dictionary
menu = {
    "A525" : 20.00,
    "AMR25" : 62.00,
    "SF-25" : 286.00,
    "VF-25" : 44.00,
    "C45" : 55.00,
    "MCL39" : 623.00,
    "F1 W16" : 290.00,
    "VCARB 02" : 72.00,
    "RB21" : 272.00,
    "FW47" : 101.00
}

#Set
common_allergens = {"gluten", "dairy", "MY NUTS"}

#Display restaurant information
display(restaurant_name, target="name1")
display(f"Owner: {owner_name}", target="owner")
display(f"Since: {year_since}", target="since")
display(f"Menu Pricelist", target="heading1")

#Display Menu Items
display(product_name[0], target="prod1")
display(f"₱{menu['A525']:.2f}", target="price1")

display(product_name[1], target="prod2")
display(f"₱{menu['AMR25']:.2f}", target="price2")

display(product_name[2], target="prod3")
display(f"₱{menu['SF-25']:.2f}", target="price3")

#Display Menu Beverages (specific cz its a different list thing)

display(beverages[0], target="prod4")
display(f"₱{menu['VF-25']:.2f}", target="price4")

display(beverages[1], target="prod5")
display(f"₱{menu['C45']:.2f}", target="price5")

display(beverages[2], target="prod6")
display(f"₱{menu['MCL39']:.2f}", target="price6")

display(beverages[3], target="prod7")
display(f"₱{menu['F1 W16']:.2f}", target="price7")

display(beverages[4], target="prod8")
display(f"₱{menu['VCARB 02']:.2f}", target="price8")

display(beverages[5], target="prod9")
display(f"₱{menu['RB21']:.2f}", target="price9")

display(beverages[6], target="prod10")
display(f"₱{menu['FW47']:.2f}", target="price10")


#Display additional informatiaon
display(f"Open: {business_hours[0]} - {business_hours[1]}", target="openingHours")

#Display order type
display(f"Dine-In Available", target="orderType")