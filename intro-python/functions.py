def calculate_ticket_price(age, is_student=False):
    if age < 13:
        if is_student:
            return "The final price is $6"
        else:
            return "The final price is $8"

    elif age <= 64:
        if is_student:
            return "The final price is $10"
        else:
            return "The final price is $12"

    else:
        if is_student:
            return "The final price is $8"
        else:
            return "The final price is $10"

print(calculate_ticket_price(20, False))
print(calculate_ticket_price(12, True)) 

