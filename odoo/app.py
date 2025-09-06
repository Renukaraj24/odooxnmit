import streamlit as st
import sqlite3
import os

st.set_page_config(
    page_title="EcoFinds - Sustainable Marketplace",
    page_icon="🌍",
    layout="wide"
)

conn = sqlite3.connect("ecofinds.db", check_same_thread=False)
c = conn.cursor()

c.execute("""CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    email TEXT UNIQUE,
    password TEXT,
    username TEXT
)""")

c.execute("""CREATE TABLE IF NOT EXISTS products(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    owner_id INTEGER,
    title TEXT,
    category TEXT,
    description TEXT,
    price REAL
)""")

c.execute("""CREATE TABLE IF NOT EXISTS cart(
    user_id INTEGER,
    product_id INTEGER
)""")

c.execute("""CREATE TABLE IF NOT EXISTS purchases(
    user_id INTEGER,
    product_id INTEGER
)""")

conn.commit()

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "user_id" not in st.session_state:
    st.session_state.user_id = None
if "page" not in st.session_state:
    st.session_state.page = "Home"


def login_page():
    col1, col2 = st.columns([2,3])

    # Left panel (purple gradient banner)
    with col1:
        st.markdown(
            """
            <div style="background: linear-gradient(135deg, #6a11cb, #2575fc);
                        height: 100vh; color: white; padding: 50px; border-radius: 15px;">
                <h1 style="margin-top:100px; font-size:40px;">🌍 EcoFinds</h1>
                <p style="font-size:20px; margin-top:20px;">
                    Buy & Sell Sustainable Second-Hand Products ♻️
                </p>
                <br><br>
                <p style="font-size:14px; opacity:0.9;">
                    Join us in making sustainability a habit 🌿
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

    # Right panel (form)
    with col2:
        st.markdown("<h2 style='text-align:center; margin-top:30px;'>Login / Sign Up</h2>", unsafe_allow_html=True)
        choice = st.radio("Select Mode", ["Login", "Sign Up"], horizontal=True)  # ✅ fixed empty label

        email = st.text_input("📧 Email")
        password = st.text_input("🔑 Password", type="password")

        if choice == "Sign Up":
            username = st.text_input("👤 Username")
            if st.button("Register", use_container_width=True):
                try:
                    c.execute("INSERT INTO users(email,password,username) VALUES (?,?,?)",
                              (email, password, username))
                    conn.commit()
                    st.success("✅ User registered! Please login.")
                except:
                    st.error("⚠️ Email already exists.")
        else:
            if st.button("Login", use_container_width=True):
                c.execute("SELECT id,username FROM users WHERE email=? AND password=?",(email,password))
                user = c.fetchone()
                if user:
                    st.session_state.logged_in = True
                    st.session_state.user_id = user[0]

                    # check if username is set
                    c.execute("SELECT username FROM users WHERE id=?",(user[0],))
                    uname = c.fetchone()[0]

                    if uname is None or uname.strip() == "":
                        st.session_state.page = "ProfileSetup"
                        st.success("🎉 Login successful! Please complete your profile.")
                    else:
                        st.session_state.page = "Home"
                        st.success(f"Welcome {uname}! 🎉 Redirecting...")
                    st.rerun()   # ✅ replaced experimental_rerun

                else:
                    st.error("❌ Invalid credentials")

        st.markdown("<p style='text-align:center;'><a href='#' style='color:#2575fc;'>Forgot Password?</a></p>", unsafe_allow_html=True)
                        
                        
import streamlit as st
import sqlite3
import os

# -----------------------------
# Database Setup
# -----------------------------
conn = sqlite3.connect("ecofinds.db", check_same_thread=False)
c = conn.cursor()

def home_page():
    # -----------------------------
    # Initialize session state
    # -----------------------------
    if 'dashboard_username' not in st.session_state:
        st.session_state.dashboard_username = "John Doe"
    if 'dashboard_useremail' not in st.session_state:
        st.session_state.dashboard_useremail = "john.doe@example.com"
    if 'dashboard_userotherinfo' not in st.session_state:
        st.session_state.dashboard_userotherinfo = "Joined on: Jan 1, 2023\nLocation: New York"
    if 'editing_profile' not in st.session_state:
        st.session_state.editing_profile = False
    if 'show_profile' not in st.session_state:
        st.session_state.show_profile = False
    if 'profile_pic' not in st.session_state:
        default_pic = "profile.png"
        if os.path.exists(default_pic):
            st.session_state.profile_pic = default_pic
        else:
            st.session_state.profile_pic = None

    # -----------------------------
    # Header with icons and logo
    # -----------------------------
    col1, col2, col3, col4, col5 = st.columns([1, 4, 1, 1, 1])

    with col1:
        st.markdown("<h3>☰</h3>", unsafe_allow_html=True)

    with col2:
        st.image("logo.png", width=100)

    with col3:
        st.markdown("<h3>🛒<sup style='font-size:0.7em; color:red;'>3</sup></h3>", unsafe_allow_html=True)

    with col4:
        if st.button("👤"):
            st.session_state.show_profile = not st.session_state.show_profile

    with col5:
        st.empty()

    # -----------------------------
    # Show profile when 👤 clicked
    # -----------------------------
    if st.session_state.show_profile:
        st.markdown("<hr style='border: 2px solid #ddd;'>", unsafe_allow_html=True)
        st.subheader("👤 User Profile")
        
        # Profile picture
        if st.session_state.profile_pic:
            if isinstance(st.session_state.profile_pic, str):  # file path
                st.image(st.session_state.profile_pic, width=100)
            else:  # uploaded file
                st.image(st.session_state.profile_pic, width=100)
        else:
            st.info("No profile picture uploaded yet.")

        # Upload new profile picture (only when editing)
        if st.session_state.editing_profile:
            uploaded_file = st.file_uploader("Upload Profile Picture", type=["png", "jpg", "jpeg"])
            if uploaded_file is not None:
                st.session_state.profile_pic = uploaded_file
                st.image(uploaded_file, width=100)  # Preview

        # Profile fields
        st.text_input("User Name", value=st.session_state.dashboard_username,
                      disabled=not st.session_state.editing_profile, key="name_field")
        st.text_input("User Email", value=st.session_state.dashboard_useremail,
                      disabled=not st.session_state.editing_profile, key="email_field")
        st.text_area("User Other Info", value=st.session_state.dashboard_userotherinfo,
                     disabled=not st.session_state.editing_profile, key="otherinfo_field")
        
        # Edit / Save buttons
        if not st.session_state.editing_profile:
            if st.button("Edit Profile"):
                st.session_state.editing_profile = True
        else:
            if st.button("Save Changes"):
                st.session_state.dashboard_username = st.session_state.name_field
                st.session_state.dashboard_useremail = st.session_state.email_field
                st.session_state.dashboard_userotherinfo = st.session_state.otherinfo_field
                st.success("Profile updated successfully!")
                st.session_state.editing_profile = False

        st.markdown("<hr style='border: 2px solid #ddd; margin-top: 20px;'>", unsafe_allow_html=True)

        # Navigation buttons
        if st.button("Go to My Listings"):
            st.session_state.page = "My Listings"
            st.rerun()


        if st.button("My Purchases"):
            st.session_state.page = "Purchases"
            st.rerun()


    # -----------------------------
    # Search and Filter Section
    # -----------------------------
    search = st.text_input("Search ....")
    
    col_sort, col_filter, col_groupby = st.columns(3)
    with col_sort:
        st.button("Sort", use_container_width=True)
    with col_filter:
        st.button("Filter", use_container_width=True)
    with col_groupby:
        st.button("Groupby", use_container_width=True)

    category = st.selectbox("📂 Filter by category",
                            ["All", "Electronics", "Clothing", "Books", "Other"],
                            label_visibility="collapsed")

    st.markdown("---")

    # -----------------------------
    # Product Display Section
    # -----------------------------
    query = "SELECT id,title,price,category FROM products"
    filters = []
    if search: 
        query += " WHERE title LIKE ?"
        filters.append(f"%{search}%")
    if category != "All":
        query += " AND category=?" if search else " WHERE category=?"
        filters.append(category)

    c.execute(query, tuple(filters))
    products = c.fetchall()

    if not products:
        st.info("No products found. Try adding one! ➕")
    else:
        cols = st.columns(3) 
        for idx, p in enumerate(products):
            with cols[idx % 3]:
                st.markdown(
                    f"""
                    <div style="border:1px solid #ddd; border-radius:10px; padding:15px; 
                                margin-bottom:15px; background-color:#f9f9f9;">
                        <h4 style="color:#2E8B57;">{p[1]}</h4>
                        <p>💰 <b>₹{p[2]}</b></p>
                        <p>📂 {p[3]}</p>
                        <div style="display:flex; gap:5px; margin-top:10px;">
                            <span style="background-color:#e0f7fa; padding:5px 8px; border-radius:5px; font-size:0.8em;">#EcoFriendly</span>
                            <span style="background-color:#fff3e0; padding:5px 8px; border-radius:5px; font-size:0.8em;">#SecondHand</span>
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )
                if st.button(f"Add to Cart 🛒 {p[0]}", key=f"add_cart_{p[0]}"):
                    c.execute("INSERT INTO cart(user_id,product_id) VALUES (?,?)",
                              (st.session_state.user_id, p[0]))
                    conn.commit()
                    st.success("✅ Added to cart!")

    st.markdown("<br>", unsafe_allow_html=True)

    # -----------------------------
    # All Categories Button
    # -----------------------------
    st.button("All Categories", use_container_width=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # -----------------------------
    # Footer
    # -----------------------------
    col_footer_1, col_footer_2, col_footer_3 = st.columns(3)
    for col in (col_footer_1, col_footer_2, col_footer_3):
        with col:
            st.markdown("<div style='border:1px solid #ddd; border-radius:10px; height:80px;'></div>", unsafe_allow_html=True)



def product_page():

    # Product Image Section
    st.header("Product Image")
    st.image("alexa.png", width=150) # Replace with your product image
    st.write("⚫ ⚫ ⚫ ⚫ ⚫") # Image pagination/indicators

    # Product Description Section
    st.subheader("Product Description")
    st.write("It should contain all the required fields.")
    st.write("---") # Separator

    # Add to Cart Button
    if st.button("Add to cart Button"):
        st.success("Product added to cart!")


def my_listings_page():
    st.header("📦 My Listings")

    # Top bar with logo, cart, and add new button
    col1, col2, col3 = st.columns([1, 0.2, 0.2])
    with col1:
        st.write("## Logo")  # Placeholder for logo
    with col2:
        st.button("🛒", help="Shopping Cart") # Cart icon
    with col3:
        if st.button("➕ Add new"):
            st.session_state.page = "add_product" # Assuming a page for adding products
            st.rerun()

    st.subheader("My Listings")

    # Search bar
    search_query = st.text_input("Search ....", key="listing_search")

    # Sort, Filter, Groupby buttons
    col_sort, col_filter, col_groupby = st.columns(3)
    with col_sort:
        st.button("Sort")
    with col_filter:
        st.button("Filter")
    with col_groupby:
        st.button("Groupby")

    c.execute("SELECT id, title, price, category, status FROM products WHERE owner_id=?", (st.session_state.user_id,))
    all_listings = c.fetchall()

    if not all_listings:
        st.info("No listings yet. Add one ➕")
        return

    # Apply search filter
    filtered_listings = [
        l for l in all_listings
        if search_query.lower() in l[1].lower() or  # title
           search_query.lower() in str(l[2]).lower() or # price
           search_query.lower() in l[3].lower() or # category
           search_query.lower() in l[4].lower() # status
    ]


    if not filtered_listings:
        st.info("No listings found matching your search criteria.")
        return

    for l in filtered_listings:
        listing_id, title, price, category, status = l
        st.markdown("---") # Separator between listings
        col_img, col_details = st.columns([0.3, 0.7])
        with col_img:
            # Placeholder for product image
            st.image("https://via.placeholder.com/100", caption="Product Image")
        with col_details:
            st.markdown(f"**Name of product:** {title}")
            st.markdown(f"**Price:** ₹{price}")
            st.markdown(f"**Category:** {category}")
            st.markdown(f"**Status:** {status}")
            st.markdown(f"**Seller:** You") # Assuming the current user is the seller

            # Add buttons for actions like Edit, Delete, View
            col_actions_1, col_actions_2 = st.columns(2)
            with col_actions_1:
                if st.button("✏️ Edit", key=f"edit_listing_{listing_id}"):
                    st.session_state.page = "edit_product"
                    st.session_state.edit_product_id = listing_id
                    st.rerun()
            with col_actions_2:
                if st.button("🗑️ Delete", key=f"delete_listing_{listing_id}"):
                    c.execute("DELETE FROM products WHERE id=?", (listing_id,))
                    conn.commit()
                    st.success("Listing Deleted!")
                    st.rerun() # Refresh the page to show updated listings

def cart_page():
    st.header("🛒 My Cart")
    c.execute("""SELECT p.id,p.title,p.price FROM cart c 
                 JOIN products p ON c.product_id=p.id 
                 WHERE c.user_id=?""",(st.session_state.user_id,))
    items = c.fetchall()
    total = 0

    if not items:
        st.info("Cart is empty 🛍️")
    for i in items:
        st.markdown(f"**{i[1]}** — ₹{i[2]}")
        total += i[2]

    if items:
        st.markdown("---")
        st.subheader(f"💰 Total: ₹{total}")
        if st.button("✅ Checkout"):
            for i in items:
                c.execute("INSERT INTO purchases(user_id,product_id) VALUES (?,?)",
                          (st.session_state.user_id,i[0]))
            c.execute("DELETE FROM cart WHERE user_id=?",(st.session_state.user_id,))
            conn.commit()
            st.success("🎉 Purchase completed!")

def purchases_page():
    st.header("📜 Previous Purchases")
    c.execute("""SELECT p.title,p.price FROM purchases pr 
                 JOIN products p ON pr.product_id=p.id 
                 WHERE pr.user_id=?""",(st.session_state.user_id,))
    purchases = c.fetchall()
    if not purchases:
        st.info("No past purchases yet.")
    for p in purchases:
        st.markdown(f"**{p[0]}** — ₹{p[1]}")


def main_app():
    if st.session_state.page == "ProfileSetup":
        profile_setup_page()
        return

    if st.session_state.page != "Home":
        st.sidebar.title("EcoFinds Menu")

        choice = st.sidebar.radio("Go to:", 
            ["Home", "Add Product", "My Listings", "Cart", "Purchases", "Profile"],
            index=["Home", "Add Product", "My Listings", "Cart", "Purchases", "Profile"].index(st.session_state.page)
        )
        st.session_state.page = choice
    else:
        
        pass # The home_page() function itself will handle its content.


    if st.session_state.page == "Home": home_page()
    elif st.session_state.page == "Add Product": product_page()
    elif st.session_state.page == "My Listings": my_listings_page()
    elif st.session_state.page == "Cart": cart_page()
    elif st.session_state.page == "Purchases": purchases_page()
    # elif st.session_state.page == "Profile": profile_page()


def profile_setup_page():
    st.header("👤 Complete Your Profile")
    st.info("Please set a username before continuing.")

    new_username = st.text_input("Enter a username")
    if st.button("Save Username"):
        if new_username.strip() == "":
            st.error("⚠️ Username cannot be empty")
        else:
            c.execute("UPDATE users SET username=? WHERE id=?", (new_username, st.session_state.user_id))

            conn.commit()
            st.session_state.page = "Home"
            st.success("✅ Profile updated! Redirecting to Home...")
            st.rerun()   # ✅ replaced experimental_rerun
            

# -----------------------------
# Entry
# -----------------------------
if __name__ == "__main__":
    if not st.session_state.logged_in:
        login_page()
    else:
        main_app()
    
