result = 2 + 3 * 4      # 14 (not 20!)
print(result)

result = (2 + 3) * 4    # 20 (parentheses first)
print(result)

age = 25
has_license = False

# AND - both must be true
can_drive = age >= 18 and has_license
print(can_drive)  # False

age = 20   
with_parents = False
has_id = True

can_travel = age >= 18 and not with_parents and has_id
print(can_travel)  # True
