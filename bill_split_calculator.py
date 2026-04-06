print('Bill Split Calculator') # Prints the title of the program

bill_amount = float(input()) # Gets the total bill amount from the user in the form of a float (decimal number)
tip_percentage = float(input()) # Gets the tip percentage from the user in the form of a float (decimal number)
number_of_people = int(input()) # Gets the number of people sharing the bill from the user in the form of an integer (whole number)

tip_amount = (tip_percentage / 100) * bill_amount # Calculates the tip amount with respect to the bill amount and the tip percentage
total_amount = bill_amount + tip_amount # Calculates the total amount including the tip

amount_per_person = total_amount / number_of_people # Calculates the amount each person needs to pay

print(f'Total (including tip): ${total_amount}') # Prints the total amount including the tip to the user
print(f'Each person pays: ${amount_per_person}') # Prints the amount each person needs to pay to the user