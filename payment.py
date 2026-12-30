import streamlit as st

st.title("💳 Payment Details")

st.subheader("Select Your Payment Method")

payment = st.radio(
"Choose Payment Method",
["Cash on Delivery", "UPI", "Debit Card", "Credit Card"]
)

if payment == "UPI":
    st.text_input("Enter UPI ID")

elif payment in ["Debit Card", "Credit Card"]:
    st.text_input("Card Holder Name")
    st.text_input("Card Number", max_chars=19)
    st.text_input("Expiry Date")
    st.text_input("CVV", type="password", max_chars=4)

if st.button("Confirm Payment"):
    if payment == "Cash on Delivery":
        st.success("Order Confirmed! 🎉")
    elif payment == "UPI":
        st.info("UPI payment details entered. Payment gateway integration is required.")
else:
    st.info("Card payment gateway integration is required.")