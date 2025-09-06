def home_page():
    st.header("Browse Products")
    search = st.text_input("Search by title")
    category = st.selectbox("Filter by category", ["All","Electronics","Clothing","Books"])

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

    for p in products:
        st.subheader(f"{p[1]} - ₹{p[2]}")
        if st.button(f"Add to Cart {p[0]}"):
            c.execute("INSERT INTO cart(user_id,product_id) VALUES (?,?)",
                      (st.session_state.user_id, p[0]))
            conn.commit()
            st.success("Added to cart!")
