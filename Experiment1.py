from collections import Counter

class Library:
    def __init__(self):
        self.member_record = {}
        self.book_record = {}

    def add_member(self,member_id, borrowed_count):
        self.member_record[member_id] = borrowed_count

    def add_book(self,book_title, borrow_count):
        self.book_record[book_title] = borrow_count

    def compute_average_books_borrowed(self):
        total = sum(self.member_record.values())
        count = len(self.member_record)
        return total/count if count > 0 else 0
    
    def book_with_highest_and_lowest_borrowing(self):
        if not self.book_record:
            return None, None
        highest =  max(self.book_record.items(), key= lambda x:x[1])
        lowest =  min(self.book_record.items(), key= lambda x:x[1])
        return highest, lowest
    
    def count_members_with_zero_borrowings(self):
        return sum(1 for count in self.member_record.values() if count == 0)
    
    def most_frequently_borrowed_book(self):
        if not self.book_record:
            return None
        count_freq = Counter(self.book_record.values())
        mode_count = count_freq.most_common(1)[0][0]
        return [book for book, count in self.book_record.items() if count == mode_count]
    
lib =  Library()

lib.add_member("S467",3)
lib.add_member("2657",8)
lib.add_member("S574",5)
lib.add_member("S789",0)

lib.add_book("Python",10)
lib.add_book("C++ Guide",5)
lib.add_book("Java Handbook",10)
lib.add_book("Data Science",2)

print("Average books borrowed:", lib.compute_average_books_borrowed())

highest, lowest = lib.book_with_highest_and_lowest_borrowing()
print("Book with highest borrowing:", highest)
print("Book with lowest borrowing:", lowest)

print("Number of members who borrowed 0 books: ", lib.count_members_with_zero_borrowings())
print("Most frequently borrowed book(s):", lib.most_frequently_borrowed_book())
