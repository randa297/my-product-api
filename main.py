from fastapi import FastAPI
import sqlite3

app = FastAPI()

def init_db():
    conn = sqlite3.connect("products_store.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS valid_products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_name TEXT NOT NULL,
            price REAL NOT NULL
        )
    """)
    conn.commit()
    conn.close()

init_db()

@app.get("/")
def home():
    return {"status": "online", "message": "مرحباً بكِ! سيرفر فحص المنتجات شغال بنجاح 🚀"}

@app.post("/check-products/")
def check_products(products: list[dict]):
    conn = sqlite3.connect("products_store.db")
    cursor = conn.cursor()
    
    saved_count = 0
    missing_count = 0
    
    with open("missing_products.txt", "a", encoding="utf-8") as log_file:
        for item in products:
            if "price" in item and item["price"] is not None:
                cursor.execute(
                    "INSERT INTO valid_products (product_name, price) VALUES (?, ?)",
                    (item["name"], item["price"])
                )
                saved_count += 1
            else:
                missing_name = item.get("name", "مجهول")
                log_file.write(f"🚨 تنبيه: المنتج [{missing_name}] سعره ناقص!\n")
                missing_count += 1
                
    conn.commit()
    conn.close()
    
    return {
        "status": "success",
        "message": "تم فحص البيانات بنجاح!",
        "saved_products": saved_count,
        "logged_missing": missing_count
    }
