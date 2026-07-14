import streamlit as st
import random

st.title("Cat Naming App")
st.write("Choose a color, language, and vibe to generate a cat name!")

color = st.selectbox(
    "Choose the cat color",
    ["White", "Black", "Orange", "Grey", "Brown"]
)

language = st.selectbox(
    "Choose a language style",
    ["English", "Malayalam", "French", "Japanese"]
)

vibe = st.selectbox(
    "Choose the cat vibe",
    ["Sleepy", "Playful", "Mysterious", "Sweet"]
)

cat_images = {
    "White": "https://images.unsplash.com/photo-1514888286974-6c03e2ca1dba?auto=format&fit=crop&w=900&q=80",
    "Black": "https://images.unsplash.com/photo-1518791841217-8f162f1e1131?auto=format&fit=crop&w=900&q=80",
    "Orange": "https://images.unsplash.com/photo-1573865526739-10659fec78a5?auto=format&fit=crop&w=900&q=80",
    "Grey": "https://tse3.mm.bing.net/th/id/OIP.gzdKCLmI_buW--m8JwSodwHaJ4?r=0&rs=1&pid=ImgDetMain&o=7&rm=3",
    "Brown": "https://images.unsplash.com/photo-1519052537078-e6302a4968d4?auto=format&fit=crop&w=900&q=80"
}

names = {
    ("White", "English"): ["Snow", "Cloud", "Pearl"],
    ("Black", "English"): ["Shadow", "Ink", "Night"],
    ("Orange", "English"): ["Mango", "Copper", "Pumpkin"],
    ("Grey", "English"): ["Ash", "Smoke", "Silver"],
    ("Brown", "English"): ["Cocoa", "Mocha", "Hazel"],

    ("White", "Malayalam"): ["Velli", "Manju", "Thulli"],
    ("Black", "Malayalam"): ["Kari", "Kannu", "Mazh"],
    ("Orange", "Malayalam"): ["Surya", "Chuvappu", "Muthu"],
    ("Grey", "Malayalam"): ["Megha", "Pattu", "Ambili"],
    ("Brown", "Malayalam"): ["Kappi", "Nila", "Chikku"],

    ("White", "French"): ["Blanc", "Neige", "Lumière"],
    ("Black", "French"): ["Noir", "Minuit", "Ombre"],
    ("Orange", "French"): ["Citron", "Miel", "Caramel"],
    ("Grey", "French"): ["Gris", "Brume", "Argent"],
    ("Brown", "French"): ["Coco", "Choco", "Noisette"],

    ("White", "Japanese"): ["Yuki", "Shiro", "Hikari"],
    ("Black", "Japanese"): ["Kuro", "Sora", "Yami"],
    ("Orange", "Japanese"): ["Momo", "Kuri", "Tora"],
    ("Grey", "Japanese"): ["Sumi", "Gin", "Kumo"],
    ("Brown", "Japanese"): ["Chai", "Neko", "Mugi"],
}

meanings = {
    "English": "A simple and cute cat name.",
    "Malayalam": "A name with a local and warm feeling.",
    "French": "A soft and elegant name.",
    "Japanese": "A gentle and stylish name."
}

vibe_words = {
    "Sleepy": "😴 soft and nap-loving",
    "Playful": "🎾 full of energy and mischief",
    "Mysterious": "🌙 quiet and magical",
    "Sweet": "💖 gentle and lovable"
}

emoji_map = {
    "White": "🤍",
    "Black": "🖤",
    "Orange": "🧡",
    "Grey": "♡",
    "Brown": "🤎"
}

if st.button("Generate Cat Name"):
    key = (color, language)

    if key in names:
        name = random.choice(names[key])
    else:
        name = "Mochi"

    st.image(cat_images[color], caption=f"{color} cat vibe", use_container_width=True)
    st.success(f"{emoji_map[color]} Your cat name is: **{name}**")
    st.write(f"Color: {color}")
    st.write(f"Language style: {language}")
    st.write(f"Vibe: {vibe_words[vibe]}")
    st.write(f"Meaning style: {meanings[language]}")