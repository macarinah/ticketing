import streamlit as st
from datetime import datetime
from zen import zenlibrary


st.title("Receipt Validator")
st.write("Enter the details from a digital receipt to verify if it is authentic.")

# .strip() removes any outer spaces the user accidentally copies
receipt_no = st.text_input("Receipt Number", placeholder="e.g. 20261129-7318").strip()
purchase_time_str = st.text_input("Purchase Time", placeholder="e.g. 2026-11-29 23:43:11").strip()
phone_str = st.text_input("Phone Number", placeholder="e.g. 12345678").strip()

if st.button("Confirm"):
    clean_phone = phone_str.replace(" ", "").replace("-", "").lstrip("+")

    if not receipt_no or not purchase_time_str or not phone_str:
        st.error("Invalid receipt: Please fill in all three fields.")
    elif not (clean_phone.isdigit() and len(clean_phone) >= 8):
        st.error("Invalid receipt: Please enter a valid phone number.")
    else:
        try:
            # Parse purchase time in the exact receipt format
            parsed_time = datetime.strptime(purchase_time_str, "%Y-%m-%d %H:%M:%S")

            # Recompute expected receipt number from phone number + purchase time
            expected_checksum = zenlibrary.generate_checksum(clean_phone, parsed_time)
            expected_receipt_no = f"{parsed_time.strftime('%Y%m%d')}-{expected_checksum}"

            if receipt_no == expected_receipt_no:
                st.success("Valid receipt! The receipt number matches the purchase time and phone number.")
            else:
                st.error("Invalid receipt! The receipt details do not match.")
        except ValueError:
            st.error("Invalid receipt: Purchase time must follow YYYY-MM-DD HH:MM:SS (e.g. 2026-11-29 23:43:11).")