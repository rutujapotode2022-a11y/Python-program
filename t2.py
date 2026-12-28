# Aim: To write an assertion to validate that a string
#      contains only alphanumeric characters

def check_username(name):
    allowed = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
    try:
        assert name != "", "username should not be empty"
        for ch in name:
            assert ch in allowed, "only letters and numbers are allowed"
        print(name, "is a valid username")
    except AssertionError as e:
        print("Error:", e)


check_username("rutuja123")
check_username("rutuja@123")

# Output:
# rutuja123 is a valid username
# Error: only letters and numbers are allowed
