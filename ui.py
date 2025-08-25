import streamlit as st
import asyncio
from data import save_profile
from main import rishta_finder
from whatsapp import send_whatsapp_message

st.title("💍 Rishta Finder Agent")
st.write("Welcome to the Rishta Finder Agent! Please fill out the form below to register a new profile.")

menu = st.sidebar.radio("Menu", ["Register Profile", "Find Rishta"])

if menu == "Register Profile":
    name = st.text_input("Name")
    age = st.number_input("Age",min_value=18, max_value=80)
    education = st.text_input("Education")
    city = st.text_input("City")
    preferences = st.text_area("Preferences (optional)")
    
    if st.button("Register"):
        save_profile({
            "name": name,
            "age": age,
            "education": education,
            "city": city,
            "preferences": preferences
        })
        st.success("Profile registered successfully!")
        
elif menu == "Find Rishta":
    requirements = st.text_area("Enter your requirements")
    phone_number = st.text_input("Enter you Whatsapp number with country code (e.g., 923001234567)")

    
    if st.button("Search"):
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        result = loop.run_until_complete(rishta_finder(requirements))
        
        st.write("Result:", result)
        
        if phone_number:
            status = send_whatsapp_message(phone_number, result)
            st.success(status)
        else:
            st.error("Please enter a valid WhatsApp number with country code.")