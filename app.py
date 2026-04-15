import random
import streamlit as st

from game import game

st.title("Snake Water Gun Game")
st.header("Choose your weapon and beat the computer!")
choices = ["snake", "water", "gun"]

images = {
    "snake": ["snake.png"],
    "water": "water.png",
    "gun": "gun.png"
}

user_input = None

st.image(images["snake"], width= 200)
if st.button("Snake"):
    user_input = "snake"


st.image(images["water"], width=200)
if st.button("Water"):
    user_input = "water"


st.image(images["gun"], width=200)
if st.button("Gun"):
    user_input = "gun"

if user_input:
    computer = random.choice(choices)

    st.subheader(f"You choose: {user_input}")
    st.image(images[user_input], width=100)

    st.subheader(f"Computer choose: {computer}")
    st.image(images[computer], width=100)

    result = game(user_input, computer)
    st.subheader(result)