def main_app():
    st.sidebar.title("EcoFinds Menu")
    choice = st.sidebar.radio("Go to:", 
        ["Home", "Add Product", "My Listings", "Cart", "Purchases", "Profile"])

    if choice == "Home": home_page()
    elif choice == "Add Product": add_product_page()
    elif choice == "My Listings": my_listings_page()
    elif choice == "Cart": cart_page()
    elif choice == "Purchases": purchases_page()
    elif choice == "Profile": profile_page()