import sqlite3

# 1. เชื่อมต่อฐานข้อมูล (จะสร้างไฟล์ Smart_Office.db ในโฟลเดอร์)
conn = sqlite3.connect('Smart_Office.db')
cursor = conn.cursor()

# 2. เปิดระบบตรวจสอบ Foreign Key 
cursor.execute("PRAGMA foreign_keys = ON;")

# 3. สร้างตารางทั้ง 5 ตารางตามที่คุยกันไว้
cursor.execute('''
CREATE TABLE IF NOT EXISTS Platforms (
    platform_id INTEGER PRIMARY KEY AUTOINCREMENT,
    platform_name TEXT NOT NULL UNIQUE
)''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS Categories (
    category_id INTEGER PRIMARY KEY AUTOINCREMENT,
    category_name TEXT NOT NULL UNIQUE
)''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS Directors (
    director_id INTEGER PRIMARY KEY AUTOINCREMENT,
    director_name TEXT NOT NULL,
    nationality TEXT
)''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS Movies (
    movie_id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    release_year INTEGER,
    duration_minutes INTEGER,
    platform_id INTEGER,
    category_id INTEGER,
    director_id INTEGER,
    FOREIGN KEY (platform_id) REFERENCES Platforms(platform_id),
    FOREIGN KEY (category_id) REFERENCES Categories(category_id),
    FOREIGN KEY (director_id) REFERENCES Directors(director_id)
)''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS Watch_List (
    watch_id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_name TEXT NOT NULL,
    movie_id INTEGER,
    added_date TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'ยังไม่ได้ดู',
    FOREIGN KEY (movie_id) REFERENCES Movies(movie_id)
)''')

# 4. ใส่ข้อมูลจำลอง (Mock Data) ตารางละ 10 รายการให้ครบตามเกณฑ์อาจารย์
platforms = [('Netflix',), ('Disney+ Hotstar',), ('Prime Video',), ('HBO Max',), ('Viu',),
             ('WeTV',), ('iQIYI',), ('Apple TV+',), ('Crunchyroll',), ('TrueID',)]
cursor.executemany("INSERT OR IGNORE INTO Platforms (platform_name) VALUES (?)", platforms)

categories = [('Action',), ('Sci-Fi',), ('Horror',), ('Romance',), ('Comedy',),
              ('Drama',), ('Thriller',), ('Anime',), ('Documentary',), ('Fantasy',)]
cursor.executemany("INSERT OR IGNORE INTO Categories (category_name) VALUES (?)", categories)

directors = [
    ('Christopher Nolan', 'British'), ('Steven Spielberg', 'American'), ('Makoto Shinkai', 'Japanese'),
    ('Bong Joon Ho', 'Korean'), ('James Cameron', 'American'), ('Quentin Tarantino', 'American'),
    ('Denis Villeneuve', 'Canadian'), ('Guillermo del Toro', 'Mexican'), ('Hayao Miyazaki', 'Japanese'),
    ('เต๋อ นวพล', 'Thai')
]
cursor.executemany("INSERT INTO Directors (director_name, nationality) VALUES (?, ?)", directors)

movies = [
    ('Inception', 2010, 148, 1, 2, 1),
    ('Interstellar', 2014, 169, 3, 2, 1),
    ('Avatar: The Way of Water', 2022, 192, 2, 10, 5),
    ('Parasite', 2019, 132, 4, 6, 4),
    ('Your Name', 2016, 106, 9, 8, 3),
    ('Spirited Away', 2001, 125, 2, 8, 9),
    ('Dune: Part Two', 2024, 166, 4, 2, 7),
    ('Pulp Fiction', 1994, 154, 1, 1, 6),
    ('ฮาวทูทิ้ง', 2019, 113, 1, 6, 10),
    ('The Shallows', 2016, 86, 10, 7, 2)
]
cursor.executemany("INSERT INTO Movies (title, release_year, duration_minutes, platform_id, category_id, director_id) VALUES (?, ?, ?, ?, ?, ?)", movies)

watchlist = [
    ('John Doe', 1, '2026-05-01', 'กำลังดู'),
    ('John Doe', 5, '2026-05-02', 'ดูจบแล้ว'),
    ('Jane Smith', 2, '2026-05-03', 'ยังไม่ได้ดู'),
    ('Somsak', 3, '2026-05-04', 'กำลังดู'),
    ('Somchai', 4, '2026-05-05', 'ยังไม่ได้ดู'),
    ('Lisa', 6, '2026-05-06', 'ดูจบแล้ว'),
    ('Alex', 7, '2026-05-07', 'ยังไม่ได้ดู'),
    ('David', 8, '2026-05-08', 'กำลังดู'),
    ('Emma', 9, '2026-05-09', 'ดูจบแล้ว'),
    ('Nadech', 10, '2026-05-10', 'ยังไม่ได้ดู')
]
cursor.executemany("INSERT INTO Watch_List (user_name, movie_id, added_date, status) VALUES (?, ?, ?, ?)", watchlist)

conn.commit()
conn.close()
print("สร้างฐานข้อมูลสำเร็จแล้วเพื่อน!")