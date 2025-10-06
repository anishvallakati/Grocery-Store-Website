import sqlite3
import os
from werkzeug.security import generate_password_hash

BASE = os.path.dirname(__file__)
DB = os.path.join(BASE, "db.sqlite3")
SCHEMA = os.path.join(BASE, "schema.sql")

def initialize_database():
    """Initialize the database with schema and sample data"""
    
    # Remove existing DB to start fresh (optional)
    if os.path.exists(DB):
        os.remove(DB)
        print("🗑️  Old database removed for fresh initialization.")

    # Read and execute schema
    try:
        with open(SCHEMA, "r", encoding='utf-8') as f:
            schema = f.read()
        
        conn = sqlite3.connect(DB)
        conn.executescript(schema)
        
        # Create a default user for development
        pw_hash = generate_password_hash("password123")
        conn.execute(
            "UPDATE users SET password = ? WHERE email = ?", 
            (pw_hash, "test@example.com")
        )
        
        # Create additional test users
        test_users = [
            ("user1@example.com", generate_password_hash("user123")),
            ("admin@example.com", generate_password_hash("admin123"))
        ]
        
        for email, password in test_users:
            try:
                conn.execute(
                    "INSERT INTO users (email, password) VALUES (?, ?)", 
                    (email, password)
                )
            except sqlite3.IntegrityError:
                pass  # User already exists
        
        conn.commit()
        conn.close()
        
        print("✅ Database initialized successfully!")
        print("📊 Sample data loaded:")
        print("   - 14 products")
        print("   - 3 test users")
        print("   - 6 sample reviews")
        print("\n🔑 Default login credentials:")
        print("   Email: test@example.com")
        print("   Password: password123")
        print("   Email: user1@example.com") 
        print("   Password: user123")
        print("   Email: admin@example.com")
        print("   Password: admin123")
        
    except Exception as e:
        print(f"❌ Error initializing database: {e}")
        return False
    
    return True

def test_database():
    """Test the database connection and data"""
    try:
        conn = sqlite3.connect(DB)
        cursor = conn.cursor()
        
        # Test products count
        cursor.execute("SELECT COUNT(*) FROM products")
        product_count = cursor.fetchone()[0]
        print(f"📦 Products in database: {product_count}")
        
        # Test users count
        cursor.execute("SELECT COUNT(*) FROM users")
        user_count = cursor.fetchone()[0]
        print(f"👥 Users in database: {user_count}")
        
        # Display sample products
        print("\n🛍️  Sample Products:")
        cursor.execute("SELECT id, name, price FROM products LIMIT 5")
        products = cursor.fetchall()
        for product in products:
            print(f"   {product[0]}. {product[1]} - ₹{product[2]}")
        
        conn.close()
        return True
        
    except Exception as e:
        print(f"❌ Database test failed: {e}")
        return False

if __name__ == "__main__":
    print("🚀 Initializing Grocery Store Database...")
    print("=" * 50)
    
    if initialize_database():
        print("\n" + "=" * 50)
        print("🧪 Testing database...")
        test_database()
        print("\n🎉 Database setup completed successfully!")
        print("\n📝 Next steps:")
        print("   1. Run: python app.py")
        print("   2. Open: http://localhost:5000")
        print("   3. Login with test@example.com / password123")
    else:
        print("\n💥 Database initialization failed!")