# Aim: To add an assertion to check that a dictionary contains a specific
#      key-value pair before proceeding with its operations

def check_student(student):
    try:
        assert "fees" in student, "fees key is missing"
        assert student["fees"] == "paid", "fees not paid"
        print("Hall ticket given to", student["name"])
    except AssertionError as e:
        print("Error:", e)
      
check_student({"name": "Priya", "fees": "paid"})
check_student({"name": "Amit", "fees": "pending"})
check_student({"name": "Neha"})

# Output:
# Hall ticket given to Priya
# Error: fees not paid
# Error: fees key is missing
