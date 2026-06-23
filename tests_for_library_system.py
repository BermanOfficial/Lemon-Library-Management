import unittest
import os
import db_handler_module
import library_operations_manager

TEST_DB_NAME = "test_library.sqlite"

class TestsForLibrarySystem(unittest.TestCase):
    
    @classmethod
    def setUpClass(cls):
        db_handler_module.DB_FILE = TEST_DB_NAME
        db_handler_module.init_db()

    def setUp(self):
        conn = db_handler_module.get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM transactions")
        cursor.execute("DELETE FROM books")
        cursor.execute("DELETE FROM members")
        conn.commit()
        conn.close()

    @classmethod
    def tearDownClass(cls):
        if os.path.exists(TEST_DB_NAME):
            os.remove(TEST_DB_NAME)

    def test_add_and_get_book(self):
        success = library_operations_manager.add_book("The Great Gatsby", "F. Scott Fitzgerald", 1925, 3)
        self.assertTrue(success)
        
        books = library_operations_manager.get_all_books()
        self.assertEqual(len(books), 1)
        self.assertEqual(books[0]['title'], "The Great Gatsby")
        self.assertEqual(books[0]['copies'], 3)

    def test_add_and_get_member(self):
        success = library_operations_manager.add_member("John Doe", "john.doe@example.com")
        self.assertTrue(success)
        
        members = library_operations_manager.get_all_members()
        self.assertEqual(len(members), 1)
        self.assertEqual(members[0]['name'], "John Doe")

    def test_borrow_and_return_book(self):
        library_operations_manager.add_book("1984", "George Orwell", 1949, 1)
        library_operations_manager.add_member("Jane Smith", "jane.smith@example.com")
        
        books = library_operations_manager.get_all_books()
        members = library_operations_manager.get_all_members()
        book_id = books[0]['id']
        member_id = members[0]['id']
        
        success, message = library_operations_manager.borrow_book(member_id, book_id)
        self.assertTrue(success)
        
        books_after_borrow = library_operations_manager.get_all_books()
        self.assertEqual(books_after_borrow[0]['copies'], 0)
        
        success2, msg2 = library_operations_manager.borrow_book(member_id, book_id)
        self.assertFalse(success2)
        
        records = library_operations_manager.get_all_transactions()
        self.assertEqual(len(records), 1)
        self.assertEqual(records[0]['status'], 'BORROWED')
        
        transaction_id = records[0]['id']
        
        success_return, message_return = library_operations_manager.return_book(transaction_id)
        self.assertTrue(success_return)
        
        books_after_return = library_operations_manager.get_all_books()
        self.assertEqual(books_after_return[0]['copies'], 1)

if __name__ == "__main__":
    unittest.main()
