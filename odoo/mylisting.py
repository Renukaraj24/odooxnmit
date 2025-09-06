import streamlit as st

# --- Data Structure (for demonstration) ---
# In a real app, you'd fetch this from a database
products_data = [
    {"id": 1, "image_url": "https://via.placeholder.com/100", "name": "Laptop Pro", "price": "$1200", "category": "Electronics", "status": "Active", "seller": "TechGiant"},
    {"id": 2, "image_url": "https://via.placeholder.com/100", "name": "Wireless Headphones", "price": "$150", "category": "Electronics", "status": "Active", "seller": "AudioMaster"},
    {"id": 3, "image_url": "https://via.placeholder.com/100", "name": "Ergonomic Office Chair", "price": "$300", "category": "Furniture", "status": "Pending", "seller": "ComfortZone"},
    {"id": 4, "image_url": "https://via.placeholder.com/100", "name": "Coffee Maker", "price": "$80", "category": "Home Appliances", "status": "Sold", "seller": "BrewGenius"},
]

# --- Functions for different pages ---

def show_home_page():
    st.title("Welcome to the Marketplace!")
    st.write("Use the navigation above to explore.")

def show_product_detail(product_id):
    # In a real app, fetch product details by product_id from a database
    product = next((p for p in products_data if p["id"] == product_id), None)

    if product:
        st.title(product["name"])
        st.image(product["image_url"], width=200)
        st.write(f"**Price:** {product['price']}")
        st.write(f"**Category:** {product['category']}")
        st.write(f"**Status:** {product['status']}")
        st.write(f"**Seller:** {product['seller']}")
        st.write("---")
        st.write("This is the detailed description of the product.")
        if st.button("Back to My Listings"):
            st.session_state.current_page = "My listings"
            st.experimental_rerun()
    else:
        st.error("Product not found.")
        if st.button("Back to My Listings"):
            st.session_state.current_page = "My listings"
            st.experimental_rerun()

def show_my_listings():
    st.header("My Listings")

    # Top right buttons: Shopping Cart and User Profile
    col1, col2, col3, col4 = st.columns([1, 1, 1, 0.2]) # Adjust column ratios
    with col3:
        if st.button("🛒", key="cart_button"):
            st.write("Navigating to Shopping Cart...")
            # Add logic for shopping cart
    with col4:
        if st.button("👤", key="profile_button"):
            st.write("Navigating to User Profile...")
            # Add logic for user profile

    # Add new button
    if st.button("+ Add new", key="add_new_listing"):
        st.write("Opening 'Add New Listing' form...")
        # Add logic to navigate to an 'Add New Listing' page/form

    # Search bar
    search_query = st.text_input("Search ....", key="search_listings")

    # Sort, Filter, Groupby buttons
    col_sort, col_filter, col_groupby = st.columns(3)
    with col_sort:
        if st.button("Sort", key="sort_listings"):
            st.write("Sorting listings...")
            # Add sorting logic
    with col_filter:
        if st.button("Filter", key="filter_listings"):
            st.write("Filtering listings...")
            # Add filtering logic
    with col_groupby:
        if st.button("Groupby", key="groupby_listings"):
            st.write("Grouping listings...")
            # Add grouping logic

    st.markdown("---") # Separator

    # --- Display Listings ---
    filtered_products = [
        p for p in products_data
        if search_query.lower() in p["name"].lower() or
           search_query.lower() in p["category"].lower() or
           search_query.lower() in p["seller"].lower()
    ]

    if not filtered_products:
        st.info("No listings found matching your criteria.")
    else:
        for product in filtered_products:
            with st.container(border=True): # Use a container with border for each product
                col_img, col_details = st.columns([1, 2])
                with col_img:
                    st.image(product["image_url"], width=100) # Placeholder image
                with col_details:
                    st.subheader(product["name"])
                    st.write(f"**Price:** {product['price']}")
                    st.write(f"**Category:** {product['category']}")
                    st.write(f"**Status:** {product['status']}")
                    st.write(f"**Seller:** {product['seller']}")
                    # Button to view product details
                    if st.button(f"View Details {product['id']}", key=f"view_details_{product['id']}"):
                        st.session_state.current_page = "Product Detail"
                        st.session_state.selected_product_id = product["id"]
                        st.experimental_rerun() # Rerun to show product detail page

# --- Main Application Logic ---
def app():
    st.sidebar.title("Navigations")

    # Initialize session state for page management if not already set
    if 'current_page' not in st.session_state:
        st.session_state.current_page = "Home"
    if 'selected_product_id' not in st.session_state:
        st.session_state.selected_product_id = None

    # Navigation buttons in the sidebar
    if st.sidebar.button("Home"):
        st.session_state.current_page = "Home"
        st.session_state.selected_product_id = None # Clear selected product
    if st.sidebar.button("My listings"):
        st.session_state.current_page = "My listings"
        st.session_state.selected_product_id = None # Clear selected product
    if st.sidebar.button("My Purchases"):
        st.session_state.current_page = "My Purchases"
        st.session_state.selected_product_id = None # Clear selected product

    # Render the appropriate page based on session state
    if st.session_state.current_page == "Home":
        show_home_page()
    elif st.session_state.current_page == "My listings":
        show_my_listings()
    elif st.session_state.current_page == "My Purchases":
        st.title("My Purchases Page")
        st.write("Content for My Purchases will go here.")
    elif st.session_state.current_page == "Product Detail" and st.session_state.selected_product_id is not None:
        show_product_detail(st.session_state.selected_product_id)


if __name__ == "__main__":
    app()