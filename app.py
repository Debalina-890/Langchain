import streamlit as st
import langchain_helper

#Page Configuration
st.set_page_config(
    page_title="2026 Restaurant Generator",
    page_icon="🍽️",
    layout="centered"
)

#Header Section
st.title("AI Restaurant Idea Generator")
st.markdown("""
            Select a cuisine from the sidebar, and our AI will dream up a 
            **unique restaurant name** and a **signature menu** for you!
            """)

# Sidebar
#st.sidebar.image("https://www.gstatic.com/lamda/images/gemini_sparkle_", width=50)
st.sidebar.title("Configuration")

# Cuisine selection dropdown
cuisine = st.sidebar.selectbox(
    "Choose a Cuisine",
    ("Indian", "Italian", "Mexican", "Arabic", "American", "Japanese", "Chinese", "Korean", "Russian", "Thai")
)

# MAIN LOGIC
if cuisine:
    with st.spinner(f"🧑‍🍳 Our AI Chef is creating {cuisine} ideas..."):
        try:
            response = langchain_helper.generate_restaurant_name_and_items(cuisine)

            st.divider()
            st.markdown(f"### Recommended Name:")
            st.success(f"**{response['restaurant_name']}**")

            # Display the Menu Items
            st.markdown(f"### Signature Menu:")

            # Split items and clean them up
            menu_items = response['menu_items'].split(",")

            for item in menu_items:
                st.write(f"{item.strip()}")

        except  Exception as e:
            st.error("Something went wrong. Please check your API key")
            st.exception(e)

st.divider()
