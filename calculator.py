import streamlit as st

# Set the page title for the Streamlit app
st.title("Simple Calculator")

# Create two columns for entering numbers side by side
col1, col2 = st.columns(2)

with col1:
    # Input for the first operand
    num1 = st.number_input("Enter first number", value=0)

with col2:
    # Input for the second operand
    num2 = st.number_input("Enter second number", value=0)

# Dropdown selector for the arithmetic operation
operation = st.selectbox("Select operation", ["+", "-", "*", "/", "**"])

if st.button("Calculate"):
    # Compute result based on selected operation
    if operation == "+":
        result = num1 + num2
    elif operation == "-":
        result = num1 - num2
    elif operation == "*":
        result = num1 * num2
    elif operation == "**":
        result = num1 ** num2
    elif operation == "/":
        if num2 != 0:
            result = num1 / num2
        else:
            # Prevent division by zero and show an error
            st.error("Cannot divide by zero!")
            result = None
    
    # Display the result when calculation is successful
    if result is not None:
        st.success(f"Result: {result}")