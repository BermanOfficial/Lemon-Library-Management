import datetime
from db_handler_module import get_connection

def add_book(title, author, year, copies=1):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO books (title, author, year, copies)
        VALUES (?, ?, ?, ?)
    ''', (title, author, year, copies))
    conn.commit()
    conn.close()
    return True

def get_all_books():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM books')
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]

def remove_book(book_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM books WHERE id = ?', (book_id,))
    conn.commit()
    conn.close()

def add_member(name, email):
    conn = get_connection()
    cursor = conn.cursor()
    today = datetime.date.today().isoformat()
    try:
        cursor.execute('''
            INSERT INTO members (name, email, join_date)
            VALUES (?, ?, ?)
        ''', (name, email, today))
        conn.commit()
        success = True
    except Exception as e:
        print(f"Error registering member: {e}")
        success = False
    finally:
        conn.close()
    return success

def get_all_members():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM members')
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]

def borrow_book(member_id, book_id):
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute('SELECT copies FROM books WHERE id = ?', (book_id,))
    book = cursor.fetchone()
    
    if not book or book['copies'] <= 0:
        conn.close()
        return False, "Book is not available for borrowing."
        
    today = datetime.date.today().isoformat()
    
    cursor.execute('''
        INSERT INTO transactions (book_id, member_id, borrow_date, status)
        VALUES (?, ?, ?, 'BORROWED')
    ''', (book_id, member_id, today))
    
    cursor.execute('''
        UPDATE books SET copies = copies - 1 WHERE id = ?
    ''', (book_id,))
    
    conn.commit()
    conn.close()
    return True, "Book successfully borrowed."

def return_book(transaction_id):
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute('SELECT book_id, status FROM transactions WHERE id = ?', (transaction_id,))
    transaction = cursor.fetchone()
    
    if not transaction or transaction['status'] == 'RETURNED':
        conn.close()
        return False, "Invalid transaction or book already returned."
        
    book_id = transaction['book_id']
    today = datetime.date.today().isoformat()
    
    cursor.execute('''
        UPDATE transactions 
        SET status = 'RETURNED', return_date = ?
        WHERE id = ?
    ''', (today, transaction_id))
    
    cursor.execute('''
        UPDATE books SET copies = copies + 1 WHERE id = ?
    ''', (book_id,))
    
    conn.commit()
    conn.close()
    return True, "Book successfully returned."

def get_all_transactions():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM transactions')
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]
