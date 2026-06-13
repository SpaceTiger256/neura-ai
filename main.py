import streamlit as st
import os
from dotenv import load_dotenv
from engine.model import generate_response
from io import BytesIO

load_dotenv()

API_KEY = os.getenv("GROQ_API_KEY")

def main():
    st.set_page_config("Neura teaching assistant.", layout="centered")
    st.session_state.setdefault("history", [])
    st.markdown("# ASK ME ANYTHING!")
    
    
    col1, col2 = st.columns([8, 1])
    with col1:
        promt = st.text_input("", label_visibility="hidden", placeholder="Enter your question")
    
    with col2:
        st.write(" ")
        st.write(" ")
        send = st.button("↑")
    
    if send:
        chat = promt.strip()
        answer = generate_response(chat, API_KEY)
        print("Generated text!")
        st.session_state.history.insert(0, {
            "question" : f"{chat}",
            "answer" : f"{answer}"
        })
    else:
        st.warning("Please enter your question first")
    for i, h in enumerate(st.session_state.history, 1):
        st.markdown(f"""
            <div class='user_bubble' style='background-color : #1e2d33; text-color : black; margin : 5px; padding : 5px; border-radius : 5px;'>
                User: {h['question']}
            </div>
            <div class='bot_bubble' style='background-color : #1e2d33; margin : 5px; padding : 5px; border-radius : 5px;'>
                Neura: {h['answer']}
            </div>
            """, unsafe_allow_html=True)
    

if __name__ == "__main__":
    main()