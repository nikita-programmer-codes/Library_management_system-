import sqlite3

class Library():
    def __init__(self):
        self.conn = sqlite3.connect("library.db")
        self.cursor = self.conn.cursor()


    def create_table(self):
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS books (
        book_id INT PRIMARY KEY,
        title VARCHAR(50),
        author TEXT ,
        category TEXT,
        quantity INT
        )
        """)

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS members 
        (member_id INT PRIMARY KEY,
        name TEXT,
        phone_number TEXT
        )
        """)

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS issued_books(
        issue_id INT PRIMARY KEY,
        book_id INT,
        members_id INT,
        issue_date TEXT,
        return_date TEXT,
        status TEXT
        )
        """)
        
        self.conn.commit()      
                
#××××

    def add_book(self):
        book_id = int(input("Enter Book_ID: "))
        
        self.cursor.execute("""
        SELECT * FROM books
        WHERE book_id = ? 
        """,(book_id,))
        
        if self.cursor.fetchone():
            print('A book with this ID already exists.')
            return
            
        title = input("What's the title: ")
        author = input("What is the name of author: ") 
        category = input("Enter category: ")
        quantity  = int(input("Enter quantity: "))
        
        if quantity < 0:
            print("Quantity can't be negative.")
            return 
        
        self.cursor.execute("""
         INSERT INTO books
         (book_id,title,author, category, quantity )
         VALUES (?,?,?,?,?)
         """,(book_id, title, author, category,  quantity))

        self.conn.commit()
        print('Books added.')   
       
#×××××

    def view_book(self):
        self.cursor.execute(
        "SELECT * FROM books ; "
        )
    
        books = self.cursor.fetchall()
    
        if not books:
            print("No books found.")
        else:
            for book in books:
                print(book)

#×××××

    def search_book(self):
        title = input('Enter title book: ')
        author = input('what is the name of author: ')
        
        self.cursor.execute("""
        SELECT * FROM books 
        WHERE author LIKE ? and title LIKE ? 
        """,(f"%{author}%",  f"%{title}%"))
    
        search = self.cursor.fetchall()
    
        if not search:
            print('No book found.')
        else:
            for book in search:
                print(book)  
            
#×××××

    def update_book(self):
        book_id = int(input("Enter book ID: "))
        
        self.cursor.execute("""
        SELECT  * FROM books 
        WHERE book_id = ?
        """,(book_id,))
        
        book = self.cursor.fetchone()
        
        if not book :
            print('No book found of this ID.')
            return 
            
    
        title = input('Enter title of book: ')
        author = input('Enter author name: ')
        category = input('Enter category: ')
        quantity = int(input('Enter quantity: '))
        
        if quantity <  0:
            print("Quantity can't be negative.")
            return 
        
        self.cursor.execute("""
        UPDATE books 
        SET  title = ? , author = ? ,category = ?, quantity  = ?
        WHERE book_id = ?
        """,(title, author, category, quantity, book_id))  
        
        self.conn.commit()
        print('Book updated Successfully.')   
        
                                        
#××××××

    def delete_book(self):  
        book_id = int(input('Enter book ID: '))  
        
        self.cursor.execute("""
        SELECT * FROM issued_books
        WHERE book_id = ? AND status = "ISSUED"
        """,(book_id,)) 
        
        book = self.cursor.fetchone()                                                      

        if book:  
            print("You can't delete this book .First return all issued copies.")      
            return
                                 
        self.cursor.execute("""  
        DELETE FROM books   
        WHERE book_id = ?  
        """,(book_id,))  
  
        self.conn.commit()  
      
        if self.cursor.rowcount > 0:  
            print('Book deleted.')  
        else:  
            print('No book found with this ID')
#×××××     
           
    def add_member(self):
        member_id = int(input('Enter members ID: '))
        self.cursor.execute("""
        SELECT * FROM members
        WHERE member_id = ? 
        """,(member_id,))
        if self.cursor.fetchone():
            print('A member with this ID already exists')
            return 
            
        name = input('Enter name: ')
        phone_number = (input('Enter phone number: '))
        
        if not phone_number.isdigit():
            print('Phone number must contain only  digits.')
            return
            
        if len(phone_number) != 10:
            print('Phone number must be 10 digits.')
            return 
    
        self.cursor.execute("""
        INSERT INTO members 
        (member_id,name,phone_number)
        VALUES(?,?,?)
        """,(member_id, name, phone_number))

        self.conn.commit()
        print('Members added.')    
    
#×××××
 
    def view_member(self):
        self.cursor.execute(
        "SELECT * FROM members ;"
        )
    
        members = self.cursor.fetchall()
    
        if not members:
            print('There are no members.')
        else:
            for member in members:
                print(member)
            
#×××××    

    def search_member(self):
        name = input("Enter name: ")
    
        self.cursor.execute("""
        SELECT * FROM members
        WHERE name = ?
        """,(name, ))
    
        search = self.cursor.fetchall()
    
        if not search:
            print('No member found of this name.')
        else:
            for book in search:
                print(book)
            
#×××××

    def delete_member(self):
        member_id = int(input('Enter members ID: '))
        self.cursor.execute("""
        SELECT *  FROM issued_books
        WHERE members_id = ? AND status = 'ISSUED'
        """,(member_id,))
        
        book = self.cursor.fetchone()
                
        if book:
            print("This member has an issued book. Return it first.")
            return
         
        self.cursor.execute ("""
        DELETE FROM members 
        WHERE member_id = ?
        """,(member_id,))
    
        self.conn.commit()
        
        if self.cursor.rowcount > 0:
            print('Deleted member.')
        else:
            print('No member found with this ID')

#×××××
                                
    def issue_book(self):
        issue_id = int(input('Enter issue_id: '))
        
        self.cursor.execute("""
        SELECT* FROM issued_books
        WHERE issue_id = ? 
        """,(issue_id,))
        
        if self.cursor.fetchone():
            print('An issue record with this ID already exists.')
            return 
            
        book_id = int(input('Enter book_id: '))
 
        self.cursor.execute("""
        SELECT quantity
        FROM books
        WHERE book_id = ? 
        """,(book_id,))
    
        book  = self.cursor.fetchone()
    
        if not book :
            print('Book not found.')
            return 
        
        elif book [0] <= 0:
            print('Book is not available.')
            return 
        
        members_id = int(input('Enter member ID: '))
    
        self.cursor.execute('''
        SELECT * FROM members 
        WHERE member_id = ? 
        ''',(members_id,))
    
        members = self.cursor.fetchone()
    
        if not members:
            print('No member found.')
            return 
   
        issue_date = input('Enter issue date: ')
        return_date = input('Enter return date: ')
        status = 'ISSUED'
        
        self.cursor.execute("""
        INSERT INTO issued_books
        (issue_id,book_id, members_id,issue_date,    return_date, status )
        VALUES (?,?,?,?,?,?) 
        """,(issue_id,book_id, members_id,  issue_date, return_date, status))  
    
        self.cursor.execute('''
        UPDATE books 
        SET quantity = quantity - 1
        WHERE book_id = ?
        ''',(book_id,))
    
        self.conn.commit()
        print('Issued books sucessfully.')

#×××××
    def view_issued_books(self):  
  
        self.cursor.execute("""
        SELECT issued_books.issue_id, 
                        members.name, 
                        books.title, 
                        issued_books.issue_date, 
                        issued_books.return_date,
                        issued_books.status
        FROM issued_books
        JOIN members
        ON issued_books.members_id = members.member_id
        JOIN books
        ON issued_books.book_id = books.book_id
        """)
        
        book = self.cursor.fetchall()
        
        if not book:
            print('No issued book found.')
        else:
            for issue_id, name, title, issue_date, return_date, status in book:
                print(f"Issue ID: {issue_id}")
                print(f"Member: {name}")
                print(f"Book: {title}")
                print(f"Issue Date: {issue_date}")
                print(f"Return Date: {return_date}")
                print(f"Status: {status}")
                print("-" * 20)                                              

#×××××

    def current_issued_books(self):
        
        self.cursor.execute("""
        SELECT issued_books.issue_id, 
                        members.name, 
                        books.title, 
                        issued_books.status
         FROM issued_books
         JOIN members
         ON issued_books.members_id = members.member_id
        JOIN books
        ON issued_books.book_id = books.book_id
        WHERE issued_books.status = "ISSUED"
        """)  
        book = self.cursor.fetchall()
        
        if not book:
            print('No issued record found.')
        else:
            for issue_id, name, title,  status in book:
                print(f"Issue ID: {issue_id}")
                print(f"Member: {name}")
                print(f"Book: {title}")
                print(f"Status: {status}")
                print("-" * 20)                                              
                                           
                            
#×××××    
    def delete_issued_records(self):
        issue_id = int(input('Enter issue ID: '))
        
        self.cursor.execute("""
        SELECT status 
        FROM issued_books
        WHERE issue_id = ? 
        """,(issue_id,))
        
        record = self.cursor.fetchone()
        
        if not record:
            print('No issue record found with this issue Id.')
            return
            
        if record[0] == "ISSUED":
            print("You can't delete a active issue record.Return the book first.")  
            return 
            
                
        self.cursor.execute("""
        DELETE FROM issued_books
        WHERE issue_id = ? 
        """,(issue_id,))
        
        self.conn.commit()
        print('Issued record deleted successfuly.')
    

#×××××

    def return_book(self):  
        issue_id = int(input('Enter issue ID: '))  
  
        self.cursor.execute('''  
        SELECT * FROM issued_books   
        WHERE issue_id = ? AND status  = "ISSUED"  
        ''',(issue_id,))  
  
        book = self.cursor.fetchone()  
  
        if not book:  
            print('No issued book found.')  
            return   
            
        book_id = book[1]
              
        self.cursor.execute("""  
        UPDATE issued_books   
        SET status  = 'RETURNED'  
        WHERE issue_id = ?  
        """,(issue_id,))  
    
           
        self.cursor.execute('''  
        UPDATE  books   
        SET quantity = quantity + 1   
        WHERE book_id= ?   
        ''',(book_id,))  
 
        self.conn.commit()      
        print('Book returned successfully.')
    
#×××××

    def update_status(self):
        status = input('What is the status: ').upper()
        issue_id = int(input('Enter issue ID: '))
        
        if status not in ['ISSUED', 'RETURNED']:
            print('Invalid status.')
            return   
                  
        self.cursor.execute("""
        SELECT * FROM issued_books
        WHERE issue_id = ?
        """,(issue_id,))
        
        book = self.cursor.fetchone()
        
        if not book:
            print('No issue book found for this member and book.')
            return

        old_status = book[5]
        
        book_id = book[ 1]
        self.cursor.execute("""
        SELECT quantity FROM books 
        WHERE book_id = ? 
        """,(book_id,))
        
        book_quantity = self.cursor.fetchone()
        
        if old_status == 'ISSUED' and status == 'RETURNED':
            quantity = book_quantity[0] + 1
            
        
        elif old_status == 'RETURNED' and status == 'ISSUED':
               
            if book_quantity[0] <= 0:
                print("Book not available.")
                return   
                
            quantity = book_quantity[0] - 1                                                                                        
        else:
            quantity = book_quantity[0]                                                                            
        self.cursor.execute("""
        UPDATE issued_books SET status = ? WHERE issue_id = ? 
        """,(status, issue_id))

        self.cursor.execute("""
        UPDATE books
        SET quantity = ? 
        WHERE book_id = ?
        """,(quantity, book_id))
                
        self.conn.commit()
            
        if self.cursor.rowcount > 0:
            print('status updated successfully.')
        else:
            print('No issue book found for this member and book.')
            
#×××××

    def update_return_date(self):
        return_date = input('Enter return date: ')
        issue_id = int(input('Enter issue ID: '))

        self.cursor.execute('''
        SELECT * FROM issued_books
        WHERE issue_id = ?
        ''', (issue_id,))

        record = self.cursor.fetchone()

        if not record:
            print('No issue record found.')
            return

        self.cursor.execute("""
        UPDATE issued_books
        SET return_date = ?
        WHERE issue_id = ?
        """, (return_date, issue_id))

        self.conn.commit()

        if self.cursor.rowcount > 0:
            print('Updated return date successfully.')
        else:
            print('No issue record found.')
            
#×××××

    def available_books(self):
    
        self.cursor.execute(
        "SELECT * FROM books WHERE quantity > 0 ;"
        )
    
        available  = self.cursor.fetchall()
    
        if not available :
            print('No availability of this book.')
        else:
            for book in available:
                print(book)
            
#×××××            
            
    def most_borrowed_book(self):
    
        self.cursor.execute("""
        SELECT books.title, 
        COUNT(*) AS borrow_count
        FROM issued_books
        JOIN books
        ON issued_books.book_id =  books.book_id
        GROUP BY books.title
        ORDER BY borrow_count DESC
        LIMIT 1;
        """)
    
        borrow =  self.cursor.fetchall()
    
        if not borrow:
            print ('There is no such borrowed books.')
        else:
            for book in borrow:
                print(book)

#×××××

    def most_active_members(self):
    
        self.cursor.execute("""
        SELECT members.name,
        COUNT(*) AS borrow_count
        FROM issued_books
        JOIN members
        ON issued_books.members_id = members.member_id
        GROUP BY members.member_id
        ORDER BY COUNT(*) DESC 
        LIMIT 1;
        """)
        
        active = self.cursor.fetchone()
    
        if not active:
            print('No active member found yet.')
        else:
            name, borrow_count = active
            print(f'Member name: {name}')
            print(f'Books borrowed: {borrow_count}')
            
#×××××

    def borrowed_books_report(self):
        self.cursor.execute("""   
        SELECT members.name, books.title, issued_books.issue_date,issued_books.status
        FROM issued_books
        JOIN members
        ON issued_books.members_id = members.member_id
        JOIN books
        ON issued_books.book_id = books.book_id;
        """)
        report = self.cursor.fetchall()
    
        if not report:
            print('No member report found')
        else:
            for name,title,issue_date, status in report :
                print(f"Member: {name}")
                print(f"Book: {title}")
                print(f"Issued Date: {issue_date}")
                print(f"Status: {status}")
                print("-" * 20)
            
#×××××

    def who_borrowed_which_book(self):
        self.cursor.execute("""
        SELECT members.name, books.title
        FROM issued_books
        JOIN members
        ON issued_books.members_id = members.member_id
        JOIN books
        ON issued_books.book_id = books.book_id
        """)
        
        books = self.cursor.fetchall()
    
        if not books:
            print('No such data found.')
        else:
            for book in books:
                print(book)
                                                                       
#×××××

    def close(self):
        self.conn.close()   
        
#××××   
       
library = Library()
library.create_table()
      
print("=== LIBRARY MANAGEMENT SYSTEM===")

print('1.add book')
print('2.view book')
print('3.search book')
print('4.update book')
print('5..delete book')
print("6.add member")
print("7.view member")
print('8.search member')
print('9.delete member')
print("10.issue book")
print('11.view issued books')
print('12.current issued books')
print('13.delete issued_records')
print("14.return book")
print('15.update status')
print('16.update return date')
print("17.available books")
print("18.most Borrowed book")
print('19.most active members')
print('20.borrowed books report')
print('21.who borrowed which book')
print('22.exit')

while True:
    try:
        choice = int(input('Enter choice: '))
    except ValueError:
        print('Please enter a valid choice.')
        continue 
    
    if choice == 1:
        library.add_book()
    elif choice == 2:
        library.view_book()
    elif choice == 3:
        library.search_book()
    elif choice == 4:
        library.update_book()
    elif choice == 5:
        library.delete_book()
    elif choice == 6:
        library.add_member()
    elif choice == 7:
        library.view_member()
    elif choice == 8:
        library.search_member()
    elif choice == 9:
        library.delete_member()
    elif choice == 10:
        library.issue_book()
    elif choice == 11:
        library.view_issued_books()
    elif choice == 12:
        library.current_issued_books()
    elif choice == 13:
        library.delete_issued_records()
    elif choice == 14:
        library.return_book()
    elif choice == 15:
        library.update_status()
    elif choice == 16:
        library.update_return_date()
    elif choice == 17:
        library.available_books()
    elif choice == 18:
        library.most_borrowed_book()
    elif choice == 19:
        library.most_active_members()
    elif choice == 20:
        library.borrowed_books_report()
    elif choice == 21:
        library.who_borrowed_which_book()
    elif choice == 22:
        library.close()
        print('Thank you for using the Library Management System')
        break
    else: 
        print("INVALID CHOICE!")
                                                            
