import streamlit as st
import json
import random
import string
from pathlib import Path

# ---------------- Page Config ----------------
st.set_page_config(page_title="🏦 Anvesh Bank", page_icon="🏦", layout="centered")

st.markdown("""
    <style>
    .main {
        background-color: #f4f6f9;
    }
    .stButton>button {
        background-color: #4CAF50;
        color: white;
        border-radius: 10px;
        height: 3em;
        width: 100%;
    }
    </style>
""", unsafe_allow_html=True)

st.title("🏦 Welcome to Anvesh Bank")
st.write("✨ Secure • Fast • Simple Banking System")

DATABASE = "Data.json"

# ---------------- Load Data ----------------
if Path(DATABASE).exists():
    with open(DATABASE, "r") as f:
        data = json.load(f)
else:
    data = []

def save_data():
    with open(DATABASE, "w") as f:
        json.dump(data, f, indent=4)

def generate_acc():
    digit = random.choices(string.digits, k=4)
    alpha = random.choices(string.ascii_letters, k=4)
    id = digit + alpha
    random.shuffle(id)
    return "".join(id)

# ---------------- Sidebar Menu ----------------
menu = st.sidebar.selectbox("📌 Select Option", [
    "Create Account",
    "Deposit Money",
    "Withdraw Money",
    "Check Details",
    "Update Details",
    "Delete Account"
])

# ---------------- CREATE ACCOUNT ----------------
if menu == "Create Account":
    st.subheader("📝 Create New Account")

    name = st.text_input("Enter your name")
    age = st.number_input("Enter your age", min_value=1)
    email = st.text_input("Enter your email")
    pin = st.text_input("Enter 4-digit PIN", type="password")

    if st.button("Create Account 🎉"):
        if age > 18 and len(pin) == 4:
            account = {
                "name": name,
                "age": age,
                "email": email,
                "pin": int(pin),
                "accountno": generate_acc(),
                "balance": 0
            }
            data.append(account)
            save_data()
            st.success("🎉 Account Created Successfully!")
            st.balloons()
            st.info(f"Your Account Number: {account['accountno']}")
        else:
            st.error("❌ Age must be above 18 and PIN must be 4 digits.")

# ---------------- DEPOSIT ----------------
elif menu == "Deposit Money":
    st.subheader("💰 Deposit Money")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")
    amount = st.number_input("Enter Amount", min_value=1)

    if st.button("Deposit 💸"):
        user = next((i for i in data if i['accountno'] == acc and str(i['pin']) == pin), None)
        if user:
            if amount <= 10000:
                user['balance'] += amount
                save_data()
                st.success("💵 Amount Deposited Successfully!")
                st.snow()
            else:
                st.error("❌ Cannot deposit more than 10000 at once.")
        else:
            st.error("❌ User Not Found")

# ---------------- WITHDRAW ----------------
elif menu == "Withdraw Money":
    st.subheader("🏧 Withdraw Money")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")
    amount = st.number_input("Enter Amount", min_value=1)

    if st.button("Withdraw 💳"):
        user = next((i for i in data if i['accountno'] == acc and str(i['pin']) == pin), None)
        if user:
            if user['balance'] >= amount:
                user['balance'] -= amount
                save_data()
                st.success("✅ Amount Withdrawn Successfully")
            else:
                st.error("❌ Insufficient Balance")
        else:
            st.error("❌ User Not Found")

# ---------------- DETAILS ----------------
elif menu == "Check Details":
    st.subheader("📄 Account Details")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")

    if st.button("Show Details 🔍"):
        user = next((i for i in data if i['accountno'] == acc and str(i['pin']) == pin), None)
        if user:
            st.success("✅ Account Found")
            st.write("👤 Name:", user['name'])
            st.write("📧 Email:", user['email'])
            st.write("💰 Balance:", user['balance'])
        else:
            st.error("❌ User Not Found")

# ---------------- UPDATE ----------------
elif menu == "Update Details":
    st.subheader("✏️ Update Account Details")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")

    user = next((i for i in data if i['accountno'] == acc and str(i['pin']) == pin), None)

    if user:
        new_name = st.text_input("New Name", value=user['name'])
        new_email = st.text_input("New Email", value=user['email'])
        new_pin = st.text_input("New PIN", type="password")

        if st.button("Update 🔄"):
            user['name'] = new_name
            user['email'] = new_email
            if new_pin:
                user['pin'] = int(new_pin)
            save_data()
            st.success("✅ Details Updated Successfully!")
    elif acc and pin:
        st.error("❌ User Not Found")

# ---------------- DELETE ----------------
elif menu == "Delete Account":
    st.subheader("🗑 Delete Account")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")

    if st.button("Delete ❌"):
        user = next((i for i in data if i['accountno'] == acc and str(i['pin']) == pin), None)
        if user:
            data.remove(user)
            save_data()
            st.success("🚫 Account Deleted Successfully")
        else:
            st.error("❌ User Not Found")