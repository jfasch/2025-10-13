# list comprehension
# ------------------

# squares = [num**2 for num in range(1,5) if num%2 == 0]
# for num in squares:
#     print(num)

# generator expression
# --------------------

# squares = (num**2 for num in range(1,5) if num%2 == 0)
# for num in squares:
#     print(num)

# set comprehension
# -----------------

# squares = {num**2 for num in range(1,5) if num%2 == 0}
# for num in squares:
#     print(num)

# dictionary comprehension
# ------------------------

squares = {num: num**2 for num in range(1,5) if num%2 == 0}
for item in squares.items():
    print(item)
