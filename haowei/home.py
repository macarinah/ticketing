import streamlit as st
## The logic for the calculation is stored in functions in mylibrary.py 
from zen import zenlibrary
#import the Ticket class from zenlibrary.py to create ticket objects and calculate their total price based on the user's inputs.
from zen.zenlibrary import Ticket
#to get the current date and set the minimum value for the date input widget to today's date, so that users cannot select a past date for their visit.
from datetime import date, datetime

st.title("Haowei's Page")
st.write("Welcome to Haowei's placeholder page!")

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
    <p>Select your visit date, ticket quantities, and optional add-ons below.</p>
</div>
""")
#session state is a dictionary-like object that allows you to store and retrieve data across different pages and reruns of the Streamlit app. It is used to maintain the state of the application, such as user inputs, selections, and other variables, so that they persist even when the user navigates between pages or interacts with the app.
#cart is a list that stores all the ticket details 
if "cart" not in st.session_state:
    st.session_state.cart = []
# show_cart is a boolean variable that determines whether the cart summary should be displayed or not. if true , the cart summary will be shown, and if false, it will be hidden.
if "show_cart" not in st.session_state:
    st.session_state.show_cart = False
#applied_promo is a string variable that stores the promo code entered by the user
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

    #user enters the type of ticket that match them
    ticket_type = st.radio(
        label = "Type of Ticket",
        options = ["Adult", "Child", "Senior", "Student"]
    )
    #displays the details of the age restrictions for each ticket type, so that users can select the appropriate ticket type based on their age.
    st.write("Age Restrictions for Ticket Types:")
    if ticket_type == "Adult":
        st.write("- Must be 13 years or older")
    elif ticket_type == "Child":
        st.write("- Must be between 3 and 12 years old")
    elif ticket_type == "Senior":
        st.write("- Must be 65 years or older")
    elif ticket_type == "Student":
        st.write("- Must be a full-time student with valid ID")

    #shows the tickettype selected
    st.write("Ticket Type Selected: ", ticket_type)

    #shows the addons that the user can choose from, can select multiple addons
    st.multiselect("Select any add-ons you want to purchase", options=["Audio Guide", "Express", "Hotel", "Transport", "Food", "Souvenir", "Parking", "Photo"], key="addon")

    #submits the ticket details to cart
    submitted = st.form_submit_button("Add to Cart")

    #if the button is clicked, the ticket details are added to the session state cart, which is a list that stores all the tickets added by the user. Each ticket is represented as a dictionary containing the guest name, ticket type, selected date, and any selected add-ons.
    if submitted:
        guestname = st.session_state.name
        if not guestname:                          # ADDED: block empty or spaces-only names
            st.warning("Please enter a guest name.")
        else:
            date_selected = st.session_state.date
            addons =  st.session_state.addon
            st.session_state.cart.append({
                "guest_name": guestname,
                "ticket_type": ticket_type,
                "date": date_selected,
                "addons": addons,

        })
        st.session_state.show_cart = True          # ADDED: auto-display Cart Summary
        st.write(f"Ticket for {guestname} added to cart!")


# shows the current cart
if st.button("Cart Summary"):
    st.session_state.show_cart = True
# if the cart summary button is clicked
if st.session_state.show_cart:
    #if the cart is empty:
    if not st.session_state.cart:
        st.info("Your cart is empty.")
    else:
        #defines a variable to store the overall total price of all tickets in the cart
        overall_ticket_total = 0
        #iterates through every ticket in cart
        for i in range(len(st.session_state.cart)):
                #details is the dictionary that contains the details of each ticket
                details = st.session_state.cart[i]
                #creates a ticket object from the class Ticket in zenlibrary.py, and calculates the total price of the individual ticket based on the user's inputs.
                my_ticket = Ticket(details["guest_name"], details["ticket_type"].lower(), details["date"])
                #calculates the total price of the individual ticket, including any selected add-ons, by calling the calculate_total method of the Ticket class. The result is stored in the indiv_ticket variable.
                indiv_ticket = my_ticket.calculate_total(details["addons"])
                #adds the individual ticket price to the overall total
                overall_ticket_total += indiv_ticket
                #displays the details of each ticket in the cart, including the guest name, selected date, ticket type, selected add-ons, and individual ticket price. It also provides a "Delete" button for each ticket, allowing users to remove tickets from the cart if needed.
                with st.container(border=True):
                    detailcol, deletecol = st.columns([4, 1])
                    with deletecol:
                        #when delete button is pressed the ticket is removed from the cart and the page reruns to reflect the changes.
                        if st.button("Delete", key=f"delete_{i}"):
                            st.session_state.cart.pop(i)
                            st.rerun()
                    #displays the details of each ticket in the cart
                    with detailcol:
                        st.write(f"**Ticket #{i+1} — Booking Details:**")
                        st.write("Guest Name: ", details["guest_name"])
                        st.write("Date Selected: ", details["date"])
                        st.write("Ticket Type: ", details["ticket_type"])
                        st.write("Add-ons Selected: ", ", ".join(details["addons"]) if details["addons"] else "None") 
                        st.write("Individual Ticket Price: $", f"{indiv_ticket:.2f}")
        # displays the overall total price of all tickets in the cart, formatted to two decimal places.           
        st.subheader(f"Grand Total: ${overall_ticket_total:.2f}")
        # allows the user to enter a promo code and apply it to the overall ticket total. If a valid promo code is applied, it calculates the discount and displays the discounted total.
        st.text_input("Enter a Promo Code (if applicable). Hint: DISCOUNT10 or DISCOUNT20", key="promo_code")
        #if the "Apply Promo Code" button is clicked, the entered promo code is stored in the session state variable applied_promo. If a promo code has been applied, it checks the validity of the promo code and calculates the discount using the promo_code_discount function from zenlibrary.py
        if st.button("Apply Promo Code"):
            st.session_state.applied_promo = st.session_state.promo_code
        if st.session_state.applied_promo:
            promo_code = st.session_state.applied_promo
            #verifues if the promo code is valid and calculates the discount based on the overall ticket total. If a valid promo code is applied, it displays the amount saved.
            discount = zenlibrary.promo_code_discount(promo_code, overall_ticket_total)
            if discount > 0:
                st.write(f"Promo Code '{promo_code}' applied! You saved ${discount:.2f}.")
            else:
                st.write(f"Promo Code '{promo_code}' is invalid or does not provide a discount.")
        if discount:
            discounted_total = overall_ticket_total - discount
            st.subheader("Code Applied! Discount: $" + f"{discount:.2f}")
            st.subheader(f"Total After Discount: ${discounted_total:.2f}")



# --- CONFIRM PURCHASE PORTION ---
        st.divider()
        st.subheader("Contact & Payment Details")
        phone_input = st.text_input("Phone Number", placeholder="e.g. 91234567", key="phone_number")
        card_input = st.text_input("Card Number (16 digits)", placeholder="e.g. 1234 5678 9012 3456", max_chars=19, key="card_number")

        clean_phone = phone_input.strip().replace(" ", "").replace("-", "").lstrip("+")
        clean_card = card_input.strip().replace(" ", "").replace("-", "")

        # --- ADDED: Confirm Purchase & Digital Receipt ---
        if "receipt_data" not in st.session_state:
            st.session_state.receipt_data = None

        # Clear old receipt automatically if cart, promo, or payment details change
        current_state = (str(st.session_state.cart), discount, clean_phone, clean_card)
        if st.session_state.receipt_data and st.session_state.receipt_data["state"] != current_state:
            st.session_state.receipt_data = None

        if st.button("Confirm Purchase"):
            # Validate phone number and 16-digit card number
            valid = True
            if not (clean_phone.isdigit() and len(clean_phone) >= 8):
                st.error("Please enter a valid phone number (at least 8 digits).")
                valid = False
            if not (clean_card.isdigit() and len(clean_card) == 16):
                st.error("Please enter a valid 16-digit card number.")
                valid = False

            if valid:
                now = datetime.now()
                checksum = zenlibrary.generate_checksum(clean_phone, now)
                receipt_no = f"{now.strftime('%Y%m%d')}-{checksum}"
                purchase_time = now.strftime("%Y-%m-%d %H:%M:%S")
                final_total = overall_ticket_total - discount

                lines = [
                    "=" * 42,
                    f"{'THEME PARK TICKETS':^42}",
                    f"{'RECEIPT':^42}",
                    "=" * 42,
                    f"{'Receipt No:':<16}{receipt_no}",
                    f"{'Purchase Time:':<16}{purchase_time}",
                    f"{'Phone No:':<16}{phone_input.strip()}",
                    f"{'Payment:':<16}Card **** **** **** {clean_card[-4:]}",
                    "-" * 42,
                ]

                for idx, details in enumerate(st.session_state.cart, start=1):
                    t = Ticket(details["guest_name"], details["ticket_type"].lower(), details["date"])
                    price = t.calculate_total(details["addons"])
                    day_type = "Weekend" if t.is_weekend else "Weekday"
                    addons_str = ", ".join(details["addons"]) if details["addons"] else "None"

                    lines.append(f"Ticket #{idx}: {details['guest_name']} ({details['ticket_type']})")
                    lines.append(f"  Visit Date:   {details['date']} ({day_type})")
                    lines.append(f"  Add-ons:      {addons_str}")
                    lines.append(f"  Price:        ${price:.2f}")

                lines.append("-" * 42)
                lines.append(f"{'Subtotal:':<16}${overall_ticket_total:.2f}")
                if discount > 0:
                    lines.append(f"{'Promo Applied:':<16}{st.session_state.applied_promo} (-${discount:.2f})")
                else:
                    lines.append(f"{'Promo Applied:':<16}None")
                lines.append(f"{'Total Paid:':<16}${final_total:.2f}")
                lines.append("=" * 42)

                st.session_state.receipt_data = {
                    "no": receipt_no,
                    "text": "\n".join(lines),
                    "state": current_state,
                }

        if st.session_state.receipt_data:
            st.success("Purchase confirmed! Your receipt is ready.")
            st.subheader(f"Receipt #{st.session_state.receipt_data['no']}")
            st.code(st.session_state.receipt_data["text"], language=None)
            st.download_button(
                label="Download Receipt (.txt)",
                data=st.session_state.receipt_data["text"],
                file_name=f"receipt_{st.session_state.receipt_data['no']}.txt",
                mime="text/plain",
            )