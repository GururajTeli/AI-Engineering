def Addition(No1: int, No2: int):
    print("No1 is : ", No1)
    print("No2 is : ", No2)

    # Without Pydantic, we need to write custom validation logic
    # manually to validate input values.

    # Value validation: Ensure No2 is greater than 0.
    if (No2 <= 0):
        raise ValueError("No2 must be greater than 0")

    # Data type validation: Ensure both inputs are integers.
    # Without Pydantic, we have to explicitly check the data types.
    if ((type(No1) == int) and (type(No2) == int)):
        print("Addition is : ", No1 + No2)
    else:
        raise TypeError("Data type mismatch")

Addition(10, -1)