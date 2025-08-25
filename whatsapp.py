import requests
import os
from dotenv import load_dotenv
from agents import function_tool
import streamlit as st

load_dotenv()

def send_whatsapp_message(to_number: str, message: str) -> str:
    """
    Send a WhatsApp message using the WhatsApp Business API.
     Args:
        to_number (str): Receiver's WhatsApp number in international format (e.g., '923001234567')
        message (str): Text message to send
    
    Returns:
        str: Status of the message sending
    """
    whatsapp_token = os.getenv("WHATSAPP_ACCESS_TOKEN")
    phone_number_id = os.getenv("PHONE_NUMBER_ID")
    
    if not whatsapp_token or not phone_number_id:
        raise ValueError("WHATSAPP_ACCESS_TOKEN and PHONE_NUMBER_ID is not set in .env file.")

    url = f"https://graph.facebook.com/v17.0/{phone_number_id}/messages"
    
    headers = {
        "Authorization": f"Bearer {whatsapp_token}",
        "Content-Type": "application/json"
    }
    payload = {
        "messaging_product": "whatsapp",
        "to": to_number,
        "type": "text",
        "text": {"body": message}
    }
    
    try:
        response = requests.post(url, json=payload, headers=headers)
        st.write("Raw API Response:", response.json())
        
        if response.status_code == 200:
            return f"Message sent successfully to {to_number}"
        else:
            return f"Failed to send message: {response.text}"
        
    except Exception as e:
        return f"Error sending message: {str(e)}"

@function_tool
def send_whatsapp_message_agent(to_number: str, message: str) -> str:
    """
    Agent tool for sending WhatsApp messages
    Send a WhatsApp message using the WhatsApp Business API.
     Args:
        to_number (str): Receiver's WhatsApp number in international format (e.g., '923001234567')
        message (str): Text message to send
    
    Returns:
        str: Status of the message sending
    """
    return send_whatsapp_message(to_number, message)