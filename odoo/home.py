import streamlit as st
import sqlite3

# Connect to database
conn = sqlite3.connect("ecofinds.db", check_same_thread=False)
c = conn.cursor()

# Initialize session state for user_id if not set
if "user_id" not in st.session_state:
    st.session_state.user_id = 1  # Replace with actual logged-in user_id in your app

def home_page():
    st.header("🛍️ Browse Products")

    search = st.text_input("🔍 Search by title")
    category = st.selectbox("📂 Filter by category", ["All","Electronics","Clothing","Books","Other"])

    query = "SELECT id,title,price,category FROM products"
    filters = []
    where_clauses = []

    if search:
        where_clauses.append("title LIKE ?")
        filters.append(f"%{search}%")
    if category != "All":
        where_clauses.append("category=?")
        filters.append(category)

    if where_clauses:
        query += " WHERE " + " AND ".join(where_clauses)

    # ✅ Execute safely based on filters
    if filters:
        c.execute(query, tuple(filters))
    else:
        c.execute(query)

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
                    </div>
                    """,
                    unsafe_allow_html=True
                )
                if st.button(f"Add to Cart 🛒 {p[0]}"):
                    c.execute("INSERT INTO cart(user_id,product_id) VALUES (?,?)",
                              (st.session_state.user_id, p[0]))
                    conn.commit()
                    st.success("✅ Added to cart!")

# Streamlit runs the script directly, so call home_page()
if __name__ == "__main__":
    home_page()
