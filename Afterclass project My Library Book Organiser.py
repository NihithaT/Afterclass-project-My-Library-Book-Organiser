from pprint import pprint

print("PART 1/ LIST OPERATIONS")

books = []
print("Empty book list : ", books)

books.append("Harry Potter")
books.append("The Hobbit")
books.append("The Hunger Games")
books.append("Narnia")
print("Initial books : ", books)

print("First book in list : ", books[0])
print("Last book in list : ", books[-1])

print("Sliced books (index 1 to 3) : ", books[1:3])

books.remove("The Hobbit")
print("After removing 'The Hobbit' : ", books)

books.sort()
print("After sorting alphabetically : ", books)

books.reverse()
print("After reversing : ", books)
print("After reversing : ", books[::-1])


print("PART 2: DICTIONARY OPERATIONS")

librarian = {
    'name' : 'Nihitha',
    'emplayee_id' : 'LIB922',
    'shift' : 'Morning',
    'contact_info' : {
        'email' : "nihitha@library.com",
        'city' : "Banglore",
        'country' : "INDIA" 
    }
}

print("Librarian Name : ", librarian['name'])
print("Librarian City : ", librarian['contact info']['city'])

librarian['fav_genre'] = 'Thriller'
print("After adding favorite genre : ")
pprint(librarian, sort_dicts=False)

librarian['fav_genre'] = 'Comedy'
print("After updating favorite genre : ")
pprint(librarian, sort_dicts=False)

librarian.pop("fav_genre")
print("After popping 'fav_genre' :")
pprint(librarian, sort_dicts=False)

print("PART 3: COMBINING LISTS INTO A DICTIONARY")

book_ids = ['BK001', 'BK002', 'BK003', 'BK004']
book_titles = ["To Kill a Moclingbird", "1984", "The Great Gatsby", "Moby Dick"]

book_directory = dict(zip(book_ids, book_titles))

print("Final Book Dictionary :")
pprint(book_directory)