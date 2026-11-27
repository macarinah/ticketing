import streamlit as st 

## The logic for the calculation is stored in functions in mylibrary.py 
import mylibrary
from datetime import date

# --- Page Directory / Navigation ---
def _home():
    pass

home = st.Page(_home, title="Home", default=True)
haowei_page = st.Page("haowei/home.py", title="Haowei", url_path="haowei")
nam_page = st.Page("nam/home.py", title="Nam", url_path="nam")
zen_page = st.Page("zen/home.py", title="Zen", url_path="zen")

pg = st.navigation([home, haowei_page, nam_page, zen_page])
pg.run()

# Stop here if viewing a teammate's page so the ticketing form doesn't appear below it
if pg.title != "Home":
    st.stop()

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

# --- Page Directory / Navigation ---
def _home():
    pass

home = st.Page(_home, title="Home", default=True)
haowei_page = st.Page("haowei/home.py", title="Haowei", url_path="haowei")
nam_page = st.Page("nam/home.py", title="Nam", url_path="nam")
zen_page = st.Page("zen/home.py", title="Zen", url_path="zen")

pg = st.navigation([home, haowei_page, nam_page, zen_page])
pg.run()

# Stop here if viewing a teammate's page so the ticketing form doesn't appear below it
if pg.title != "Home":
    st.stop()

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



## User Interface ---------------------------------------------------------------------
## This file shows you streamlit code for two parts.
## Data Entry - how to make widgets to get the user inputs. 
## Calculation - how to get the result from the user inputs. 
## ------------------------------------------------------------------------------------


## Data Entry -------------------------------------------------------------------------
## Shows you the code to 
## 1) write a text on the screen
## 2) obtain a number input from the user using a box
## 3) obtain a number input from the user using a slider
## 4) allow user to select one out of several choices using a radio button
## The key attribute enables you to retrieve the data entered for that widget from st.session_state 
## ------------------------------------------------------------------------------------


st.write("Tales of Lanfang Tickets")
#date based pricing : price is different depending on the date selected. For example, if the date is a weekend, the price is higher than a weekday.
st.date_input("Select a date", min_value=date.today(), key="date")
#for the user to enter the number of adults and children tickets they want to purchase, with a minimum of 0 and a maximum of 10 for each. The step parameter allows the user to increase or decrease the value by 1.
st.number_input("Number of adults", min_value=0, max_value=10, step=1, key="adults")
st.number_input("Number of children", min_value=0, max_value=10, step=1, key="children")
st.slider("How many audio guides do you want to rent?", min_value=0, max_value=3, step=1, key="rental")
#entering a promo code for a discount on the total price of the tickets. which will be calculated in the final total price. The key attribute allows the application to retrieve the value entered by the user for that widget from st.session_state.
st.text_input("Enter a Promo Code (if applicable)", key="promo_code")

## Code is written here to show you how a radio button works
ticket_type = st.radio( 
    label = "Type of Ticket",
    options = ["Peak", "Off-Peak"]
)
st.write("Ticket Type Selected: ", ticket_type)


## Calculation -------------------------------------------------------------------------
## Shows you the code to 
## 1) declare a button and detect if it is clicked through the if-statement 
## 2) obtain the user's inputs from the respective widgets using st.session_state 
## 3) call the functions in mylibrary.py to get the result
## 4) display the outcome in a streamlit table using a python dictionary 
## ------------------------------------------------------------------------------------ 
if st.button('Get Total'):
    st.write('Calculating Your Total ...')

    adults = st.session_state.adults
    children = st.session_state.children 
    rental = st.session_state.rental 
    date_selected = st.session_state.date
    promo_code = st.session_state.promo_code

    adults_price, children_price = mylibrary.calculate_total(adults,children)
    guides_cost = mylibrary.audio_guides(st.session_state.rental)

    total_price = adults_price + children_price + guides_cost

    data = {"Total Price for Adults": adults_price,
            "Total Price for Children": children_price, 
            "ticket_type": ticket_type,
            "audio_guides cost": guides_cost,
            "Total you have to pay": total_price
            }

    st.table(data)
else:
    st.write('Please Key In The Quantity')