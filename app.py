from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)
DB_NAME = 'Smart_Office.db'

def get_db_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn

@app.route('/')
def index():
    conn = get_db_connection()
    movies = conn.execute('SELECT movie_id, title, release_year FROM Movies').fetchall()
    
    query = '''
        SELECT 
            wl.watch_id,
            wl.user_name,
            m.title,
            m.release_year,
            p.platform_name,
            c.category_name,
            d.director_name,
            wl.status
        FROM Watch_List wl
        JOIN Movies m ON wl.movie_id = m.movie_id
        JOIN Platforms p ON m.platform_id = p.platform_id
        JOIN Categories c ON m.category_id = c.category_id
        JOIN Directors d ON m.director_id = d.director_id
        ORDER BY wl.watch_id DESC
    '''
    watchlist = conn.execute(query).fetchall()
    conn.close()
    return render_template('index.html', movies=movies, watchlist=watchlist)

@app.route('/add', methods=['POST'])
def add_movie():
    user_name = request.form['user_name']
    movie_id = request.form['movie_id']
    added_date = request.form['added_date']
    status = request.form['status']
    
    conn = get_db_connection()
    conn.execute('''
        INSERT INTO Watch_List (user_name, movie_id, added_date, status)
        VALUES (?, ?, ?, ?)
    ''', (user_name, movie_id, added_date, status))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

@app.route('/update/<int:watch_id>', methods=['POST'])
def update_status(watch_id):
    new_status = request.form['status']
    conn = get_db_connection()
    conn.execute('UPDATE Watch_List SET status = ? WHERE watch_id = ?', (new_status, watch_id))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

@app.route('/delete/<int:watch_id>')
def delete_movie(watch_id):
    conn = get_db_connection()
    conn.execute('DELETE FROM Watch_List WHERE watch_id = ?', (watch_id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    print("กำลังเปิดระบบหน้าเว็บคลังภาพยนตร์สตรีมมิ่งโทนสีขาวฟ้า...")
    app.run(debug=True)