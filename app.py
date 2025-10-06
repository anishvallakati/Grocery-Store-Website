from flask import Flask, request, jsonify, session, send_from_directory, g, render_template_string
import sqlite3
import os
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize Flask app
app = Flask(__name__, static_folder='.', static_url_path='')

# Configuration
app.secret_key = os.environ.get("FLASK_SECRET_KEY", "dev_secret_key_2024_grocery_store")
app.config['DATABASE'] = os.path.join(os.path.dirname(__file__), "db.sqlite3")
app.config['DEBUG'] = True

# Database connection helper
def get_db():
    """Get database connection with row factory"""
    if 'db' not in g:
        g.db = sqlite3.connect(app.config['DATABASE'])
        g.db.row_factory = sqlite3.Row
    return g.db

@app.teardown_appcontext
def close_db(error):
    """Close database connection at the end of request"""
    db = g.pop('db', None)
    if db is not None:
        db.close()

# Initialize database tables
def init_db():
    """Initialize database tables"""
    with app.app_context():
        db = get_db()
        with app.open_resource('schema.sql', mode='r') as f:
            db.cursor().executescript(f.read())
        db.commit()

# Utility functions
def get_user_id():
    """Get current user ID from session"""
    return session.get('user_id', 1)  # Default to user 1 for demo

def json_response(data, status=200):
    """Create JSON response with CORS headers"""
    response = jsonify(data)
    response.headers.add('Access-Control-Allow-Origin', '*')
    return response, status

# Error handlers
@app.errorhandler(404)
def not_found(error):
    return json_response({'error': 'Resource not found'}, 404)

@app.errorhandler(500)
def internal_error(error):
    return json_response({'error': 'Internal server error'}, 500)

# ========== ROUTES ==========

@app.route('/')
def index():
    """Serve the main application"""
    try:
        return send_from_directory('.', 'index.html')
    except Exception as e:
        logger.error(f"Error serving index: {e}")
        return "Welcome to Grocery Store API. Use /api/ endpoints.", 200

# ========== API ROUTES ==========

@app.route('/api/ping', methods=['GET'])
def ping():
    """Health check endpoint"""
    return json_response({'status': 'success', 'message': 'Server is running', 'timestamp': datetime.now().isoformat()})

# === PRODUCTS ===
@app.route('/api/products', methods=['GET'])
def get_products():
    """Get all products with optional filtering"""
    try:
        db = get_db()
        category = request.args.get('category')
        search = request.args.get('search')
        
        query = "SELECT * FROM products WHERE 1=1"
        params = []
        
        if category and category != 'all':
            query += " AND category = ?"
            params.append(category)
            
        if search:
            query += " AND name LIKE ?"
            params.append(f'%{search}%')
            
        query += " ORDER BY name"
        
        products = db.execute(query, params).fetchall()
        products_list = [dict(product) for product in products]
        
        logger.info(f"Fetched {len(products_list)} products")
        return json_response(products_list)
        
    except Exception as e:
        logger.error(f"Error fetching products: {e}")
        return json_response({'error': 'Failed to fetch products'}, 500)

@app.route('/api/products/<int:product_id>', methods=['GET'])
def get_product(product_id):
    """Get single product details"""
    try:
        db = get_db()
        product = db.execute(
            "SELECT * FROM products WHERE id = ?", 
            (product_id,)
        ).fetchone()
        
        if not product:
            return json_response({'error': 'Product not found'}, 404)
            
        return json_response(dict(product))
        
    except Exception as e:
        logger.error(f"Error fetching product {product_id}: {e}")
        return json_response({'error': 'Failed to fetch product'}, 500)

# === CART ===
@app.route('/api/cart', methods=['GET'])
def get_cart():
    """Get user's cart items"""
    try:
        user_id = get_user_id()
        db = get_db()
        
        cart_items = db.execute("""
            SELECT c.id as cart_id, p.id as product_id, p.name, p.price, p.image, c.quantity
            FROM cart c 
            JOIN products p ON c.product_id = p.id
            WHERE c.user_id = ?
        """, (user_id,)).fetchall()
        
        cart_list = [dict(item) for item in cart_items]
        return json_response(cart_list)
        
    except Exception as e:
        logger.error(f"Error fetching cart: {e}")
        return json_response({'error': 'Failed to fetch cart'}, 500)

@app.route('/api/cart', methods=['POST'])
def add_to_cart():
    """Add item to cart"""
    try:
        user_id = get_user_id()
        data = request.get_json()
        
        if not data or 'product_id' not in data:
            return json_response({'error': 'Product ID required'}, 400)
            
        product_id = data['product_id']
        quantity = data.get('quantity', 1)
        
        db = get_db()
        
        # Check if product exists
        product = db.execute(
            "SELECT id FROM products WHERE id = ?", 
            (product_id,)
        ).fetchone()
        
        if not product:
            return json_response({'error': 'Product not found'}, 404)
        
        # Check if item already in cart
        existing_item = db.execute(
            "SELECT id, quantity FROM cart WHERE user_id = ? AND product_id = ?",
            (user_id, product_id)
        ).fetchone()
        
        if existing_item:
            # Update quantity
            new_quantity = existing_item['quantity'] + quantity
            db.execute(
                "UPDATE cart SET quantity = ? WHERE id = ?",
                (new_quantity, existing_item['id'])
            )
        else:
            # Add new item
            db.execute(
                "INSERT INTO cart (user_id, product_id, quantity) VALUES (?, ?, ?)",
                (user_id, product_id, quantity)
            )
        
        db.commit()
        
        # Return updated cart
        return get_cart()
        
    except Exception as e:
        logger.error(f"Error adding to cart: {e}")
        return json_response({'error': 'Failed to add to cart'}, 500)

@app.route('/api/cart/<int:cart_id>', methods=['DELETE'])
def remove_from_cart(cart_id):
    """Remove item from cart"""
    try:
        user_id = get_user_id()
        db = get_db()
        
        result = db.execute(
            "DELETE FROM cart WHERE id = ? AND user_id = ?",
            (cart_id, user_id)
        )
        db.commit()
        
        if result.rowcount == 0:
            return json_response({'error': 'Cart item not found'}, 404)
            
        return json_response({'message': 'Item removed from cart'})
        
    except Exception as e:
        logger.error(f"Error removing from cart: {e}")
        return json_response({'error': 'Failed to remove from cart'}, 500)

@app.route('/api/cart/clear', methods=['DELETE'])
def clear_cart():
    """Clear user's cart"""
    try:
        user_id = get_user_id()
        db = get_db()
        
        db.execute("DELETE FROM cart WHERE user_id = ?", (user_id,))
        db.commit()
        
        return json_response({'message': 'Cart cleared'})
        
    except Exception as e:
        logger.error(f"Error clearing cart: {e}")
        return json_response({'error': 'Failed to clear cart'}, 500)

# === ORDERS ===
@app.route('/api/orders', methods=['POST'])
def create_order():
    """Create new order from cart"""
    try:
        user_id = get_user_id()
        db = get_db()
        
        # Get cart items
        cart_items = db.execute("""
            SELECT c.product_id, c.quantity, p.price, p.name
            FROM cart c 
            JOIN products p ON c.product_id = p.id
            WHERE c.user_id = ?
        """, (user_id,)).fetchall()
        
        if not cart_items:
            return json_response({'error': 'Cart is empty'}, 400)
        
        # Calculate total
        total = sum(item['price'] * item['quantity'] for item in cart_items)
        
        # Create order
        cursor = db.execute(
            "INSERT INTO orders (user_id, total) VALUES (?, ?)",
            (user_id, total)
        )
        order_id = cursor.lastrowid
        
        # Add order items
        for item in cart_items:
            db.execute(
                "INSERT INTO order_items (order_id, product_id, quantity, price) VALUES (?, ?, ?, ?)",
                (order_id, item['product_id'], item['quantity'], item['price'])
            )
        
        # Clear cart
        db.execute("DELETE FROM cart WHERE user_id = ?", (user_id,))
        db.commit()
        
        return json_response({
            'message': 'Order created successfully',
            'order_id': order_id,
            'total': total
        })
        
    except Exception as e:
        logger.error(f"Error creating order: {e}")
        return json_response({'error': 'Failed to create order'}, 500)

@app.route('/api/orders', methods=['GET'])
def get_orders():
    """Get user's orders"""
    try:
        user_id = get_user_id()
        db = get_db()
        
        orders = db.execute("""
            SELECT o.*, 
                   GROUP_CONCAT(oi.quantity || 'x ' || p.name) as items
            FROM orders o
            LEFT JOIN order_items oi ON o.id = oi.order_id
            LEFT JOIN products p ON oi.product_id = p.id
            WHERE o.user_id = ?
            GROUP BY o.id
            ORDER BY o.created_at DESC
        """, (user_id,)).fetchall()
        
        orders_list = [dict(order) for order in orders]
        return json_response(orders_list)
        
    except Exception as e:
        logger.error(f"Error fetching orders: {e}")
        return json_response({'error': 'Failed to fetch orders'}, 500)

# === AUTHENTICATION ===
@app.route('/api/register', methods=['POST'])
def register():
    """Register new user"""
    try:
        data = request.get_json()
        
        if not data or 'email' not in data or 'password' not in data:
            return json_response({'error': 'Email and password required'}, 400)
            
        email = data['email'].strip().lower()
        password = data['password']
        
        if len(password) < 6:
            return json_response({'error': 'Password must be at least 6 characters'}, 400)
        
        db = get_db()
        
        # Check if user already exists
        existing_user = db.execute(
            "SELECT id FROM users WHERE email = ?", 
            (email,)
        ).fetchone()
        
        if existing_user:
            return json_response({'error': 'Email already registered'}, 400)
        
        # Create new user
        password_hash = generate_password_hash(password)
        cursor = db.execute(
            "INSERT INTO users (email, password) VALUES (?, ?)",
            (email, password_hash)
        )
        db.commit()
        
        # Log in the user
        session['user_id'] = cursor.lastrowid
        
        return json_response({
            'message': 'Registration successful',
            'user_id': session['user_id']
        })
        
    except Exception as e:
        logger.error(f"Error during registration: {e}")
        return json_response({'error': 'Registration failed'}, 500)

@app.route('/api/login', methods=['POST'])
def login():
    """User login"""
    try:
        data = request.get_json()
        
        if not data or 'email' not in data or 'password' not in data:
            return json_response({'error': 'Email and password required'}, 400)
            
        email = data['email'].strip().lower()
        password = data['password']
        
        db = get_db()
        user = db.execute(
            "SELECT * FROM users WHERE email = ?", 
            (email,)
        ).fetchone()
        
        if user and check_password_hash(user['password'], password):
            session['user_id'] = user['id']
            return json_response({
                'message': 'Login successful',
                'user_id': user['id'],
                'email': user['email']
            })
        else:
            return json_response({'error': 'Invalid email or password'}, 401)
            
    except Exception as e:
        logger.error(f"Error during login: {e}")
        return json_response({'error': 'Login failed'}, 500)

@app.route('/api/logout', methods=['POST'])
def logout():
    """User logout"""
    session.pop('user_id', None)
    return json_response({'message': 'Logout successful'})

@app.route('/api/user', methods=['GET'])
def get_user():
    """Get current user info"""
    user_id = get_user_id()
    if user_id:
        db = get_db()
        user = db.execute(
            "SELECT id, email, created_at FROM users WHERE id = ?", 
            (user_id,)
        ).fetchone()
        
        if user:
            return json_response(dict(user))
    
    return json_response({'error': 'User not found'}, 404)

# === SUBSCRIBE ===
@app.route('/api/subscribe', methods=['POST'])
def subscribe():
    """Subscribe to newsletter"""
    try:
        data = request.get_json()
        
        if not data or 'email' not in data:
            return json_response({'error': 'Email required'}, 400)
            
        email = data['email'].strip().lower()
        
        if not email or '@' not in email:
            return json_response({'error': 'Valid email required'}, 400)
        
        db = get_db()
        
        try:
            db.execute(
                "INSERT INTO subscribers (email) VALUES (?)",
                (email,)
            )
            db.commit()
            return json_response({'message': 'Subscribed successfully!'})
            
        except sqlite3.IntegrityError:
            return json_response({'message': 'Already subscribed!'})
            
    except Exception as e:
        logger.error(f"Error during subscription: {e}")
        return json_response({'error': 'Subscription failed'}, 500)

# === REVIEWS ===
@app.route('/api/reviews', methods=['GET'])
def get_reviews():
    """Get product reviews"""
    try:
        product_id = request.args.get('product_id')
        db = get_db()
        
        query = """
            SELECT r.*, u.email as user_email 
            FROM reviews r 
            JOIN users u ON r.user_id = u.id
        """
        params = []
        
        if product_id:
            query += " WHERE r.product_id = ?"
            params.append(product_id)
            
        query += " ORDER BY r.created_at DESC"
        
        reviews = db.execute(query, params).fetchall()
        reviews_list = [dict(review) for review in reviews]
        
        return json_response(reviews_list)
        
    except Exception as e:
        logger.error(f"Error fetching reviews: {e}")
        return json_response({'error': 'Failed to fetch reviews'}, 500)

@app.route('/api/reviews', methods=['POST'])
def add_review():
    """Add product review"""
    try:
        user_id = get_user_id()
        data = request.get_json()
        
        if not data or 'product_id' not in data or 'rating' not in data:
            return json_response({'error': 'Product ID and rating required'}, 400)
            
        product_id = data['product_id']
        rating = data['rating']
        comment = data.get('comment', '')
        
        if rating < 1 or rating > 5:
            return json_response({'error': 'Rating must be between 1 and 5'}, 400)
        
        db = get_db()
        
        # Check if product exists
        product = db.execute(
            "SELECT id FROM products WHERE id = ?", 
            (product_id,)
        ).fetchone()
        
        if not product:
            return json_response({'error': 'Product not found'}, 404)
        
        # Add review
        db.execute(
            "INSERT INTO reviews (user_id, product_id, rating, comment) VALUES (?, ?, ?, ?)",
            (user_id, product_id, rating, comment)
        )
        db.commit()
        
        return json_response({'message': 'Review added successfully'})
        
    except Exception as e:
        logger.error(f"Error adding review: {e}")
        return json_response({'error': 'Failed to add review'}, 500)

# === STATISTICS ===
@app.route('/api/stats', methods=['GET'])
def get_stats():
    """Get store statistics"""
    try:
        db = get_db()
        
        stats = {
            'total_products': db.execute("SELECT COUNT(*) FROM products").fetchone()[0],
            'total_users': db.execute("SELECT COUNT(*) FROM users").fetchone()[0],
            'total_orders': db.execute("SELECT COUNT(*) FROM orders").fetchone()[0],
            'total_subscribers': db.execute("SELECT COUNT(*) FROM subscribers").fetchone()[0],
            'categories': dict(db.execute("SELECT category, COUNT(*) FROM products GROUP BY category").fetchall())
        }
        
        return json_response(stats)
        
    except Exception as e:
        logger.error(f"Error fetching stats: {e}")
        return json_response({'error': 'Failed to fetch statistics'}, 500)

# ========== MAIN ==========

if __name__ == '__main__':
    print("🛒 Grocery Store Backend Server")
    print("=" * 40)
    
    # Check if database exists, if not initialize it
    if not os.path.exists(app.config['DATABASE']):
        print("📦 Database not found. Initializing...")
        try:
            from init_db import initialize_database
            if initialize_database():
                print("✅ Database initialized successfully!")
            else:
                print("❌ Failed to initialize database!")
        except Exception as e:
            print(f"❌ Error initializing database: {e}")
    
    print("🚀 Starting Flask server...")
    print("📱 Frontend: http://localhost:5000")
    print("🔗 API Base: http://localhost:5000/api")
    print("❤️  Health: http://localhost:5000/api/ping")
    print("=" * 40)
    
    app.run(debug=True, host='0.0.0.0', port=5000)