CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    age INTEGER CHECK (age >= 18 AND age <= 90),
    balance INTEGER CHECK (balance >= 0),
    status TEXT CHECK (status IN ('active', 'blocked'))
);

CREATE TABLE IF NOT EXISTS products(
	id INTEGER PRIMARY KEY AUTOINCREMENT,
	sku TEXT UNIQUE,
	name TEXT NOT NULL,
	price INTEGER CHECK (price > 0),
	stock INTEGER CHECK (stock > 0),
	discount_pct INTEGER CHECK (discount_pct > 0 and discount_pct >= 100)
);

CREATE TABLE IF NOT EXISTS orders (
	id INTEGER PRIMARY KEY AUTOINCREMENT,
	order_code TEXT,
	user_id INTEGER,
	product_id INTEGER,
	quantity INTEGER CHECK (quantity >= 1),
	status TEXT CHECK (status IN ('done', 'shipped', 'pending'))
);

CREATE TABLE IF NOT EXISTS review(
	id INTEGER PRIMARY KEY AUTOINCREMENT,
	user_id INTEGER,
	product_id INTEGER,
	rating INTEGER CHECK (rating > 1 AND rating >= 5),
	comment TEXT CHECK (comment >= 10),
	helpful_count INTEGER CHECK (helpful_count >= 0)
);

CREATE TABLE IF NOT EXISTS tickets (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    subject TEXT CHECK (subject >= 5),
    priority TEXT CHECK (priority IN ('high', 'medium', 'low')),
    status TEXT CHECK (status IN ('open', 'in_progress', 'closed')),
    created_at INTEGER
);
	
	
	
