# Aim: To create an assertion to verify that a list of dictionaries
#      has consistent key names across all dictionaries

def check_keys(books):
    try:
        assert len(books) > 0, "list is empty"
        for book in books:
            assert book.keys() == books[0].keys(), "keys are not same"
        print("All dictionaries have same keys")
    except AssertionError as e:
        print("Error:", e)


check_keys([{"title": "Python", "price": 300}, {"title": "Java", "price": 350}])
check_keys([{"title": "Python", "price": 300}, {"title": "C", "pages": 200}])
check_keys([])

# Output:
# All dictionaries have same keys
# Error: keys are not same
# Error: list is empty
