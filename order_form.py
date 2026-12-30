import streamlit as st
import re

st.set_page_config(page_title="Food Order Form", page_icon="🍔")

st.title("🍽️ Food Ordering Form")

st.write("Welcome! Please enter your food order details.")

with st.form("food_order"):

    name = st.text_input("Customer Name")

    mobile = st.text_input("Mobile Number",max_chars=10,placeholder="enter 10 digits only")


    food = st.selectbox(
        "Select Your Food",
        ["Pizza", "Burger", "Dosa"]
    )

    quantity = st.number_input(
        "Quantity", min_value=1, max_value=20, value=1
    )

    address = st.text_area("Delivery Address")

    payment = st.selectbox(
        "Payment Method",
        ["Cash on Delivery", "UPI"]
    )

    submit = st.form_submit_button("Place Order")

    if re.fullmatch(r"[6-9][0-9]{9}", mobile):
            st.success("valid mobile number")
            st.success("Your Order Successfully Placed! 🎉")
            st.write("Customer:", name)
            st.write("phone_no:", mobile)
            st.write("Food:", food)
            st.write("Quantity:", quantity)
            st.write("Payment:", payment)
    elif submit:
          st.error("invalid mobile number")
    else:
          st.error("please full the details")
if st.button("Continue to Payment"):
    st.switch_page("pages/payment.py")