import streamlit as st 

## The logic for the calculation is stored in functions in mylibrary.py 
from zen import zenlibrary
from zen.zenlibrary import Ticket
from datetime import date


# --- Page Directory / Navigation ---
def _home():
    pass

home = st.Page(_home, title="Home", default=True)
haowei_page = st.Page("haowei/home.py", title="Haowei", url_path="haowei")
nam_page = st.Page("nam/home.py", title="Nam", url_path="nam")
zen_page = st.Page("zen/home.py", title="Zen", url_path="zen")
discount = 0

st.subheader("Team Pages")
col1, col2, col3 = st.columns(3)
with col1:
    st.page_link(haowei_page, label="Haowei's Page", icon="👤")
with col2:
    st.page_link(nam_page, label="Nam's Page", icon="👤")
with col3:
    st.page_link(zen_page, label="Zen's Page", icon="👤")
st.divider()
# -----------------------------------

st.html("""
<div class="hero-banner">
    <h1>Theme Park Ticket Calculator</h1>
    <p>Select your visit date, ticket quantities, and optional audio guides below.</p>
</div>
""")
#using session state to store the cart items, so that the user can add multiple tickets to the cart and then view the cart summary at the end. The cart is a dictionary where the key is the guest name and the value is another dictionary containing the ticket type, date, and addons selected by the user.
if "cart" not in st.session_state:
    st.session_state.cart = []
if "show_cart" not in st.session_state:
    st.session_state.show_cart = False
if "applied_promo" not in st.session_state:
    st.session_state.applied_promo = ""

Overall_Ticket_total = 0
with st.form("ticket_form", clear_on_submit=True):
    #user will submit each individual ticket to the cart, and then the total price will be calculated at the end when the user clicks on the "Get Total" button.
    st.write("Add your ticket details below:")
    st.text_input("Guest Name" , key="name")
#date based pricing : price is different depending on the date selected. For example, if the date is a weekend, the price is higher than a weekday.
    st.date_input("Select a date", min_value=date.today(), key="date")
    st.write("Please note that a weekend ticket will incur a 20 percent surcharge on the base ticket price.")

    #for the user to enter the number of adults and children tickets they want to purchase, with a minimum of 0 and a maximum of 10 for each. The step parameter allows the user to increase or decrease the value by 1.
    ticket_type = st.radio(
        label = "Type of Ticket",
        options = ["Adult", "Child", "Senior", "Student"]
    )
    st.write("Ticket Type Selected: ", ticket_type)

    # st.slider("How many audio guides do you want to rent?", min_value=0, max_value=3, step=1, key="rental")
    st.multiselect("Select any add-ons you want to purchase", options=["Audio Guide", "Express", "Hotel", "Transport", "Food", "Souvenir", "Parking", "Photo"], key="addon")
    # st.slider("How many audio guides do you want to rent?", min_value=0, max_value=3, step=1, key="addon")
    #entering a promo code for a discount on the total price of the tickets. which will be calculated in the final total price. The key attribute allows the application to retrieve the value entered by the user for that widget from st.session_state.
    # st.text_input("Enter a Promo Code (if applicable)", key="promo_code")

    submitted = st.form_submit_button("Add to Cart")

    if submitted:
        
        guestname = st.session_state.name
        # my_ticket = Ticket(guestname, ticket_type.lower())
        date_selected = st.session_state.date
        # promo_code = st.session_state.promo_code
        addons =  st.session_state.addon
        st.session_state.cart.append({
            "guest_name": guestname,
            "ticket_type": ticket_type,
            "date": date_selected,
            "addons": addons,
            # "promo_code": promo_code
        })
        st.write(f"Ticket for {guestname} added to cart!")



if st.button("Cart Summary"):
    st.session_state.show_cart = True
if st.session_state.show_cart:
    if not st.session_state.cart:
        st.info("Your cart is empty.")
    else:
        overall_ticket_total = 0
        #
        for i in range(len(st.session_state.cart)):
                details = st.session_state.cart[i]
                my_ticket = Ticket(details["guest_name"], details["ticket_type"].lower(), details["date"])
                indiv_ticket = my_ticket.calculate_total(details["addons"])
                overall_ticket_total += indiv_ticket

                with st.container(border=True):
                    detailcol, deletecol = st.columns([4, 1])
                    with deletecol:
                        if st.button("Delete", key=f"delete_{i}"):
                            st.session_state.cart.pop(i)
                            st.rerun()
                    with detailcol:
                        st.write(f"**Ticket #{i+1} — Booking Details:**")
                        st.write("Guest Name: ", details["guest_name"])
                        st.write("Date Selected: ", details["date"])
                        st.write("Ticket Type: ", details["ticket_type"])
                        st.write("Add-ons Selected: ", ", ".join(details["addons"]) if details["addons"] else "None") 
                        # st.write("Promo Code Entered: ", details["promo_code"] if details["promo_code"] else "None")
                        st.write("Individual Ticket Price: $", f"{indiv_ticket:.2f}")
                    
        st.subheader(f"Grand Total: ${overall_ticket_total:.2f}")
        st.text_input("Enter a Promo Code (if applicable)", key="promo_code")
        if st.button("Apply Promo Code"):
            st.session_state.applied_promo = st.session_state.promo_code
        if st.session_state.applied_promo:
            promo_code = st.session_state.applied_promo
            discount = zenlibrary.promo_code_discount(promo_code, overall_ticket_total)
            if discount > 0:
                st.write(f"Promo Code '{promo_code}' applied! You saved ${discount:.2f}.")
            else:
                st.write(f"Promo Code '{promo_code}' is invalid or does not provide a discount.")
        if discount:
            discounted_total = overall_ticket_total - discount
            st.subheader("Code Applied! Discount: $" + f"{discount:.2f}")
            st.subheader(f"Total After Discount: ${discounted_total:.2f}")

## User Interface ---------------------------------------------------------------------
## This file shows you streamlit code for two parts.
## Data Entry - how to make widgets to get the user inputs. 
## Calculation - how to get the result from the user inputs. 
## --------------------------------------------------------------------------------


## Data Entry -------------------------------------------------------------------------
## Shows you the code to 
## 1) write a text on the screen
## 2) obtain a number input from the user using a box
## 3) obtain a number input from the user using a slider
## 4) allow user to select one out of several choices using a radio button
## The key attribute enables you to retrieve the data entered for that widget from st.session_state 
## ------------------------------------------------------------------------------------


# st.write("Tales of Lanfang Tickets")
# #date based pricing : price is different depending on the date selected. For example, if the date is a weekend, the price is higher than a weekday.
# st.date_input("Select a date", min_value=date.today(), key="date")
# #for the user to enter the number of adults and children tickets they want to purchase, with a minimum of 0 and a maximum of 10 for each. The step parameter allows the user to increase or decrease the value by 1.
# st.number_input("Number of adults", min_value=0, max_value=10, step=1, key="adults")
# st.number_input("Number of children", min_value=0, max_value=10, step=1, key="children")
# # st.slider("How many audio guides do you want to rent?", min_value=0, max_value=3, step=1, key="rental")
# st.multiselect("Select any add-ons you want to purchase", options=["Audio Guide", "Express", "Hotel", "Transport", "Food", "Souvenir", "Parking", "Photo"], key="addon")
# # st.slider("How many audio guides do you want to rent?", min_value=0, max_value=3, step=1, key="addon")
# #entering a promo code for a discount on the total price of the tickets. which will be calculated in the final total price. The key attribute allows the application to retrieve the value entered by the user for that widget from st.session_state.
# st.text_input("Enter a Promo Code (if applicable)", key="promo_code")

## Code is written here to show you how a radio button works
# ticket_type = st.radio( 
#     label = "Type of Ticket",
#     options = ["Peak", "Off-Peak"]
# )
# st.write("Ticket Type Selected: ", ticket_type)


## Calculation -------------------------------------------------------------------------
## Shows you the code to 
## 1) declare a button and detect if it is clicked through the if-statement 
## 2) obtain the user's inputs from the respective widgets using st.session_state 
## 3) call the functions in zenlibrary.py to get the result
## 4) display the outcome in a streamlit table using a python dictionary 
## ------------------------------------------------------------------------------------ 
# if st.button('Get Total'):
#     st.write('Calculating Your Total ...')

#     # adults = st.session_state.adults
#     # children = st.session_state.children 
#     # rental = st.session_state.rental 
#     # date_selected = st.session_state.date
#     # promo_code = st.session_state.promo_code
#     # addons =  st.session_state.addon

#     # adults_price, children_price = zenlibrary.calculate_total(adults,children)
#     # # guides_cost = zenlibrary.audio_guides(st.session_state.rental)


#     total_price = adults_price + children_price + guides_cost

#     data = {"Total Price for Adults": adults_price,
#             "Total Price for Children": children_price, 
#             "ticket_type": ticket_type,
#             "audio_guides cost": guides_cost,
#             "Total you have to pay": total_price
#             }

#     st.table(data)
# else:
#     st.write('Please Key In `The Quantity')