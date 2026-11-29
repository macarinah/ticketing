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
            "adult": 10,
            "child": 5,
            "senior": 7,
            "student": 8
        }
    
    def __init__(self, name, type):
        self.name = name
        self.type = type
        # get the base price from the price chart based on the ticket type. If the type is not found, default to 0.00
        self.base_price = self.price_chart.get(self.type, 0.00)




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

## Make It Yours ---------------------------------------------------------------------
## You are now ready to design your own ticketing scheme 
## And modify the code so that the web application works according to your design. 
## ------------------------------------------------------------------------------------
