# Aim: To modify the check_positive_number() function to assert that
#      the number is neither None nor 0 before performing any other checks

def check_positive_number(num):
    try:
        assert num is not None and num != 0, "number should not be None or zero"
        assert num > 0, "number should be positive"
        print(num, "is a positive number")
    except AssertionError as e:
        print("Error:", e)


check_positive_number(25)
check_positive_number(0)
check_positive_number(None)
check_positive_number(-7)

# Output:
# 25 is a positive number
# Error: number should not be None or zero
# Error: number should not be None or zero
# Error: number should be positive
