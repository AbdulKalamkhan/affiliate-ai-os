import sqlite3
from config.paths import DB_FILE


class Database:

    def __init__(self):
        self.db_path = str(DB_FILE)
        self.create_tables()

    # =====================================================
    # Database Connection
    # =====================================================

    def connect(self):
        return sqlite3.connect(self.db_path)

    # =====================================================
    # Create Tables
    # =====================================================

    def create_tables(self):

        conn = self.connect()
        cursor = conn.cursor()

        # ================= PRODUCTS =================

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS products(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            name TEXT NOT NULL,

            price REAL DEFAULT 0,

            affiliate_url TEXT,

            image_url TEXT,

            description TEXT,

            pinterest_status TEXT DEFAULT 'Pending',

            seo_status TEXT DEFAULT 'Pending',

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

        )
        """)

        # ================= SEO PACKAGES =================

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS seo_packages(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            product_id INTEGER NOT NULL,

            seo_title TEXT,

            pinterest_title TEXT,

            pinterest_description TEXT,

            amazon_description TEXT,

            hashtags TEXT,

            geo_keywords TEXT,

            aeo_keywords TEXT,

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

            FOREIGN KEY(product_id)
            REFERENCES products(id)
            ON DELETE CASCADE

        )
        """)

        # ================= PINTEREST PACKAGES =================

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS pinterest_packages(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            product_id INTEGER NOT NULL,

            pin_title TEXT,

            pin_description TEXT,

            keywords TEXT,

            hashtags TEXT,

            image_path TEXT,

            export_status TEXT DEFAULT 'Pending',

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

            FOREIGN KEY(product_id)
            REFERENCES products(id)
            ON DELETE CASCADE

        )
        """)

        # ================= ANALYTICS =================

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS analytics(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            product_id INTEGER,

            event TEXT,

            event_value TEXT,

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

        )
        """)

        conn.commit()
        conn.close()

    # =====================================================
    # Add Product
    # =====================================================

    def add_product(
        self,
        name,
        price,
        affiliate_url,
        image_url,
        description
    ):

        conn = self.connect()
        cursor = conn.cursor()

        cursor.execute("""
        INSERT INTO products(

            name,
            price,
            affiliate_url,
            image_url,
            description

        )
        VALUES(?,?,?,?,?)
        """, (

            name,
            price,
            affiliate_url,
            image_url,
            description

        ))

        conn.commit()
        conn.close()

    # =====================================================
    # Get All Products
    # =====================================================

    def get_products(self):

        conn = self.connect()
        cursor = conn.cursor()

        cursor.execute("""

        SELECT

            id,

            name,

            price,

            affiliate_url,

            image_url,

            description,

            pinterest_status,

            seo_status,

            created_at

        FROM products

        ORDER BY id DESC

        """)

        data = cursor.fetchall()

        conn.close()

        return data

    # =====================================================
    # Get One Product
    # =====================================================

    def get_product(self, product_id):

        conn = self.connect()
        cursor = conn.cursor()

        cursor.execute("""

        SELECT *

        FROM products

        WHERE id=?

        """, (product_id,))

        data = cursor.fetchone()

        conn.close()

        return data