import streamlit as st
import langchain_helper

st.title("Restaurant Name Generator")

cuisine = st.sidebar.selectbox(
    "Pick Cuisine Type",
    ["Italian", "Chinese", "Mexican", "Indian", "French"]
)

if cuisine:

    response = langchain_helper.generate_restaurant_name_and_items(cuisine)
    restaurant_name = response["restaurant_name"].strip()
    menu_items = response["menu_items"].strip().split("\n")

    st.header(restaurant_name)
    st.subheader("Menu Items")

    for index, item in enumerate(menu_items, start=1):
        item = item.strip()
        if item:
            st.write(f"{index}. {item}")