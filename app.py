from flask import Flask, render_template_string, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "secret123"

# Sample products
products = [
    {"id": 1, "name": "Laptop", "price": 800},
    {"id": 2, "name": "Phone", "price": 500},
    {"id": 3, "name": "Headphones", "price": 100},
]

# Home / Product List
@app.route("/")
def home():
    return render_template_string("""
    <h1>Simple E-Commerce Store</h1>
    <ul>
        {% for product in products %}
        <li>
            {{ product.name }} - ${{ product.price }}
            <a href="/add/{{ product.id }}">Add to Cart</a>
        </li>
        {% endfor %}
    </ul>
    <a href="/cart">View Cart</a>
    """, products=products)

# Add to Cart
@app.route("/add/<int:product_id>")
def add_to_cart(product_id):
    cart = session.get("cart", [])
    cart.append(product_id)
    session["cart"] = cart
    return redirect(url_for("home"))

# View Cart
@app.route("/cart")
def cart():
    cart = session.get("cart", [])
    cart_items = [p for p in products if p["id"] in cart]
    total = sum(item["price"] for item in cart_items)

    return render_template_string("""
    <h1>Your Cart</h1>
    <ul>
        {% for item in cart_items %}
        <li>{{ item.name }} - ${{ item.price }}</li>
        {% endfor %}
    </ul>
    <h3>Total: ${{ total }}</h3>
    <a href="/checkout">Checkout</a><br><br>
    <a href="/">Back to Store</a>
    """, cart_items=cart_items, total=total)

# Checkout
@app.route("/checkout")
def checkout():
    session.pop("cart", None)
    return "<h1>Order Placed Successfully! ✅</h1><a href='/'>Shop Again</a>"

if __name__ == "__main__":
    app.run(debug=True)

