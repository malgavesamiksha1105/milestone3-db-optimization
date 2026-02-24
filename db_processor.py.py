import sqlite3
import random
import time
conn = sqlite3.connect("sentiment.db")
cursor = conn.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS reviews (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    text TEXT,
    sentiment TEXT
)
""")

conn.commit()
# Generate 1 Million rows
positive_words = ["good", "excellent", "great", "happy", "love"]
negative_words = ["bad", "worst", "sad", "hate", "poor"]
print("Generating 1 million rows...")
start_time = time.time()
for _ in range(1000000):
    if random.random() > 0.5:
        word = random.choice(positive_words)
        sentiment = "positive"
    else:
        word = random.choice(negative_words)
        sentiment = "negative"
 cursor.execute("INSERT INTO reviews (text, sentiment) VALUES (?, ?)", 
                   (f"This product is {word}", sentiment))

conn.commit()

print("Data inserted in:", time.time() - start_time, "seconds")
print("\nFetching positive reviews WITHOUT index...")
start_time = time.time()

cursor.execute("SELECT * FROM reviews WHERE sentiment='positive'")
cursor.fetchall()

no_index_time = time.time() - start_time
print("Time without index:", no_index_time)
print("\nCreating index...")
cursor.execute("CREATE INDEX idx_sentiment ON reviews(sentiment)")
conn.commit() 
print("Fetching positive reviews WITH index...")
start_time = time.time()

cursor.execute("SELECT * FROM reviews WHERE sentiment='positive'")
cursor.fetchall()

with_index_time = time.time() - start_time
print("Time with index:", with_index_time)

print("\nPerformance Improvement:", no_index_time - with_index_time, "seconds")

conn.close()
