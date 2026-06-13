from engine.model import generate_response
import streamlit as st
from dotenv import load_dotenv
import os

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")


def main():
    st.session_state.setdefault("history", [])
    ch1, ch2, ch3 = st.columns([1,4, 1])
    c1, c2, c3 = st.columns([1, 3, 1])

    c2.markdown("# ASK ME ANYTHING!")
    c2.markdown("*Enter your question*")
    
    input_col, button_col = c2.columns([5, 1])

    chat = input_col.text_input("Enter your question:", label_visibility="collapsed")
    send = button_col.button("↑")
    
    if send:
        answer = generate_response(chat.strip(), GROQ_API_KEY)
        st.session_state.history.insert(0,{
            "question" : f"{chat.strip()}",
            "answer" : f"{answer}"
        })
    
    html='<div class="history">'
    for i, h in enumerate(st.session_state.history,1):
        html+=f"""<div class="card">
            <div class="q">Q{i}: {h['question']}</div>
            <div class="a">{h['answer']}</div>
        </div>"""
    html+="</div>"
    
    ch2.markdown(html, unsafe_allow_html=True)



if __name__ == "__main__":
    main()
