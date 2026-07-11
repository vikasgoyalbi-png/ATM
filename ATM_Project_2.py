# Initial account details
import streamlit as st

# Default account details
ACCOUNT_NUMBER = 60399476
PASSWORD = 8645

# Initialize session state
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "balance" not in st.session_state:
    st.session_state.balance = 50000


# Login Section
if not st.session_state.logged_in:
    st.title("🏧 ATM Login")

    acc = st.number_input("Enter Account Number", step=1, format="%d")
    pwd = st.number_input(
        "Enter Password",
        step=1,
        format="%d"
    )

    if st.button("Login"):
        if acc == ACCOUNT_NUMBER and pwd == PASSWORD:
            st.session_state.logged_in = True
            st.success("Login Successful!")
            st.rerun()
        else:
            st.error("Invalid Account Number or Password")

# ATM Dashboard
else:
    st.title("🏧 ATM System")

    menu = st.sidebar.radio(
        "Select Operation",
        ["Balance Enquiry", "Cash Deposit", "Cash Withdrawal", "Logout"]
    )

    # Balance Enquiry
    if menu == "Balance Enquiry":
        st.subheader("Balance Enquiry")
        st.info(f"Your current balance is ₹{st.session_state.balance:,.2f}")

    # Cash Deposit
    elif menu == "Cash Deposit":
        st.subheader("Cash Deposit")

        deposit_amount = st.number_input(
            "Enter amount to deposit",
            min_value=0.0,
            step=100.0
        )

        if st.button("Deposit"):
            if deposit_amount > 0:
                st.session_state.balance += deposit_amount
                st.success("Amount deposited successfully")
                st.write(
                    f"Updated Balance: ₹{st.session_state.balance:,.2f}"
                )
            else:
                st.error("Invalid amount")

    # Cash Withdrawal
    elif menu == "Cash Withdrawal":
        st.subheader("Cash Withdrawal")

        withdraw_amount = st.number_input(
            "Enter amount to withdraw",
            min_value=0.0,
            step=100.0
        )

        if st.button("Withdraw"):
            if withdraw_amount <= 0:
                st.error("Invalid amount")

            elif withdraw_amount > st.session_state.balance:
                st.error("Insufficient balance")

            else:
                st.session_state.balance -= withdraw_amount
                st.success("Please collect your cash")
                st.write(
                    f"Remaining Balance: ₹{st.session_state.balance:,.2f}"
                )

    # Logout
    elif menu == "Logout":
        if st.button("Logout"):
            st.session_state.logged_in = False
            st.success("Logged out successfully")
            st.rerun()