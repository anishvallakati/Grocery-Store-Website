-- Drop existing tables if they exist
DROP TABLE IF EXISTS users;
DROP TABLE IF EXISTS products;
DROP TABLE IF EXISTS cart;
DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS subscribers;
DROP TABLE IF EXISTS reviews;

-- Users table
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    email TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Products table
CREATE TABLE products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    price REAL NOT NULL,
    image TEXT,
    category TEXT,
    description TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Cart table
CREATE TABLE cart (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    product_id INTEGER,
    quantity INTEGER DEFAULT 1,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(user_id) REFERENCES users(id),
    FOREIGN KEY(product_id) REFERENCES products(id)
);

-- Orders table
CREATE TABLE orders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    total REAL,
    status TEXT DEFAULT 'pending',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(user_id) REFERENCES users(id)
);

-- Order items table
CREATE TABLE order_items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    order_id INTEGER,
    product_id INTEGER,
    quantity INTEGER,
    price REAL,
    FOREIGN KEY(order_id) REFERENCES orders(id),
    FOREIGN KEY(product_id) REFERENCES products(id)
);

-- Subscribers table
CREATE TABLE subscribers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    email TEXT UNIQUE NOT NULL,
    subscribed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Reviews table
CREATE TABLE reviews (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    product_id INTEGER,
    rating INTEGER CHECK(rating >= 1 AND rating <= 5),
    comment TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(user_id) REFERENCES users(id),
    FOREIGN KEY(product_id) REFERENCES products(id)
);

-- Insert sample products
INSERT INTO products (name, price, image, category, description) VALUES
  ('Fresh Orange', 5.95, 'product-1.png', 'fruits', 'Sweet and juicy oranges packed with vitamin C'),
  ('Organic Onion', 6.83, 'product-2.png', 'vegetables', 'Fresh organic onions for your kitchen'),
  ('Premium Meat', 9.52, 'product-3.png', 'meat', 'High-quality fresh meat'),
  ('Fresh Cabbage', 3.56, 'product-4.png', 'vegetables', 'Crisp and fresh cabbage'),
  ('Organic Potato', 5.32, 'product-5.png', 'vegetables', 'Organic potatoes from local farms'),
  ('Fresh Avocado', 7.89, 'product-6.png', 'fruits', 'Creamy and nutritious avocados'),
  ('Organic Carrot', 3.00, 'product-7.png', 'vegetables', 'Sweet organic carrots'),
  ('Fresh Lemon', 0.50, 'product-8.png', 'fruits', 'Tangy fresh lemons'),
  ('Tomato', 4.20, 'product-1.png', 'vegetables', 'Ripe red tomatoes'),
  ('Banana', 3.75, 'product-2.png', 'fruits', 'Sweet yellow bananas'),
  ('Broccoli', 6.50, 'product-3.png', 'vegetables', 'Fresh green broccoli'),
  ('Apple', 4.80, 'product-4.png', 'fruits', 'Crisp red apples'),
  ('Spinach', 2.99, 'product-5.png', 'vegetables', 'Organic spinach leaves'),
  ('Grapes', 8.25, 'product-6.png', 'fruits', 'Sweet seedless grapes');

-- Create a default user (password will be hashed in init script)
INSERT INTO users (email, password) VALUES ('test@example.com', 'temp_password');

-- Insert sample reviews
INSERT INTO reviews (user_id, product_id, rating, comment) VALUES
  (1, 1, 5, 'Very fresh and sweet oranges!'),
  (1, 2, 4, 'Good quality onions'),
  (1, 3, 5, 'Excellent meat quality'),
  (1, 4, 4, 'Fresh cabbage, good value'),
  (1, 5, 5, 'Perfect potatoes for cooking'),
  (1, 6, 4, 'Creamy avocados, will buy again');