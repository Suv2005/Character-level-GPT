import streamlit as st
import torch
st.title("🎭 Shakespeare GPT")

prompt = st.text_input("Enter your prompt")

if st.button("Generate"):
    st.write("Model output goes here")

model.load_state_dict(torch.load("shakespeare.pt"))
model.eval()

prompt = st.text_input("Prompt")

if st.button("Generate"):
    output = generate_text(prompt)
    st.write(output)
st.title("🎭 Shakespeare Chatbot")

temperature = st.slider(
    "Temperature",
    0.1,
    2.0,
    1.0
)

length = st.slider(
    "Max tokens",
    50,
    500,
    200)

prompt = st.text_area("You")

if st.button("Generate"):
    answer = generate_text(prompt, temperature)
    st.success(answer)