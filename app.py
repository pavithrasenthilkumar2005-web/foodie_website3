import streamlit as st

st.markdown("""
<style>

/* Mobile responsive design */

.block-container {
    padding: 1rem;
    max-width: 100%;
}

[data-testid="stImage"] img {
    width: 100%;
    height: auto;
    object-fit: cover;
}

@media screen and (max-width: 768px) {

    .block-container {
        padding: 0.5rem;
    }

    h1 {
        font-size: 24px;
    }

    h2 {
        font-size: 20px;
    }

    button {
        width: 100%;
    }
}

</style>
""", unsafe_allow_html=True)

st.set_page_config(
    page_title="FOODIE",
    page_icon="🍕",
    layout="wide"
)

st.markdown("""
<style>

/.*Website background */
.stApp {
background-color:#fff8f0;
}
/* Title Animation */
.food-title {
color: #ff5722;
font-size: 50px;
Text-align: Center;
animation:  float 2s infinite ease-in-out;
} 
/* Floatig Effect */
@Keyframes float {
0% {
transform:
translateY(0px);
}
50% {
transform:
translateY(-112px);
}
100% {
transform:
translateY(0px);
}
}
/*Welcome message Animation */
.welcome{
text-alig: center;
color: #333333;
animation: slide 3s ease;
}
/*slide effect */
@Keyframes slide{
from{
transform:
translateX(-100px);
opacity: 0;
}
to{
transform: translateX(0);
opacity: 1;
}
}
/*Food Image Animation */
div[data-testid="stImage"] imag{
width: 200px;
height: 150px;
object-fit: cover;
border-radius: 15px;
animation: fade 5s ease-in;
transition: transform 0.5s ease;
}
/* Fade Effect */
@keyframes fade {
    from {
        opacity: 0;
    }
    to {
        opacity: 1;
    }
}

/* Image Hover Effect */
div[data-testid="stImage"] img:hover {
    transform: scale(1.1);
}

/* Button Design */
.stButton > button {
    background-color: #ff5722;
    color: white;
    border-radius: 10px;
    border: none;
    transition: 0.4s;
}

/* Button Hover Animation */
.stButton > button:hover {
    background-color: #e64a19;
    transform: scale(1.1);
}

</style>
}

</style>
""", unsafe_allow_html=True)

# Animated Title
st.markdown(
    '<h1 class="food-title">🍕 FOODIE</h1>',
    unsafe_allow_html=True
)

# Animated Welcome Message
st.markdown(
    '<h3 class="welcome">Delicious Food, Delivered Fresh!</h3>',
    unsafe_allow_html=True
)

# Food Categories
st.markdown("## Explore Categories")

col1, col2, col3 = st.columns(3)

with col1:
    st.write("🍕 Pizza")

with col2:
    st.write("🍔 Burger")

with col3:
    st.write("🥞 Dosa")

st.markdown("## Popular Food")

food1, food2, food3 = st.columns(3)

with food1:
    st.image("https://images.unsplash.com/photo-1568901346375-23c9450c58cd?w=500")
    st.subheader("Chicken Burger")
    st.write("₹149")
    st.button("order now",key="burger") 
with food2:
    st.image("https://images.unsplash.com/photo-1571407970349-bc81e7e96d47?w=500")
    st.subheader("Cheese Pizza")
    st.write("₹199")
    st.button("order now",key="pizza")
with food3:
    st.image("https://images.unsplash.com/photo-1668236543090-82eba5ee5976?w=500")
    st.subheader("Crispy Dosa")
    st.write("₹100")
    st.button("order now",key="crispy dosa")
if st.button("Order Now"):
    st.switch_page("pages/order_form.py")
