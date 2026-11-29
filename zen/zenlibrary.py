## Business Logic ---------------------------------------------------------------------
## This file stores functions that implement the business logic.
## 1) calculate_total: Takes in the number of adults and children and returns the total price. 
## Currently, it returns 0,0. Modify the code so that it returns the total price of the tickets. 
##
## 2) audio_guides: Takes in the number of items and return the total price.
## Currently, it returns 0. Modify the code so that it returns the total price according to the number of items. 
## ------------------------------------------------------------------------------------
class Ticket:
    price_chart = {
            "adult": 50,
            "child": 30,
            "senior": 20,
            "student": 30
        }
    addon_price_chart = {
            "audio_guide": 3,
            "express": 20,
            "hotel": 100,
            "transport": 50,
            "food": 10,
            "souvenir": 5,
            "parking": 10,
            "photo": 20    
        }
    weekend_price_multiplier = 1.2
    
    def __init__(self, name, type,date):
        self.name = name
        self.type = type
        self.date = date
        self.is_weekend = self.date.weekday() >= 5  # Check if the date is a weekend (Saturday or Sunday)
        # get the base price from the price chart based on the ticket type. If the type is not found, default to 0.00
        self.base_price = self.price_chart.get(self.type, 0.00)
        if self.is_weekend:
            self.base_price *= self.weekend_price_multiplier
        

    def get_addon_price(self, addon):
        cleanlist = []
        for i in addon:
            cleanlist.append(i.lower().replace(" ", "_"))
        total_addon_price = sum(self.addon_price_chart.get(addon, 0.00) for addon in cleanlist)
        return total_addon_price


         
        # get the addon price from the addon price chart based on the addon type. If the type is not found, default to 0.00
    

    
    def calculate_total(self, addons):
        total_price = self.base_price + self.get_addon_price(addons)
        return total_price

    
def promo_code_discount(promo_code, total_price):
    if promo_code == "DISCOUNT10":
        discount = 0.10 * total_price
    elif promo_code == "DISCOUNT20":
        discount = 0.20 * total_price
    else:
        discount = 0.00
    return discount




def calculate_total( adults, children ):
    price_chart = {
        "ADULT_PRICE": 10,
        "CHILD_PRICE": 5,
        "SENIOR_PRICE": 7,
        "STUDENT_PRICE": 8
    }
    ADULT_PRICE = price_chart["ADULT_PRICE"]
    CHILD_PRICE = price_chart["CHILD_PRICE"]
    SENIOR_PRICE = price_chart["SENIOR_PRICE"]
    STUDENT_PRICE = price_chart["STUDENT_PRICE"]

    return (adults * ADULT_PRICE), (children * CHILD_PRICE)

def audio_guides(items): 
    PRICE_PER_ITEM = 3
    total = items * PRICE_PER_ITEM
    return total


def generate_checksum(clean_phone, now):
    time_num = int(now.strftime("%Y%m%d%H%M%S")) 
    total = int(clean_phone) + time_num
    checksum = ((total * 7) // 3) % 9000 + 1000
    return checksum

## Make It Yours ---------------------------------------------------------------------
## You are now ready to design your own ticketing scheme 
## And modify the code so that the web application works according to your design. 
## ------------------------------------------------------------------------------------
