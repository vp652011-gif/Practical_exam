print("Welcome To The Bill Splitter App!")

again = "y"

while again == "y":

    total_bill_amount = float(input("Enter Total Bill Amount:"))

    if total_bill_amount < 0:
        print("Invalid Bill Amount")
        continue

    number_of_people = int(input("Enter The Number Of People:"))

    if number_of_people < 1:
        number_of_people = int(input(
            "Invalid number! Enter The Number Of People Again: "
        ))

    tip_percentage = int(input(
        "Enter Tip Percentage (0/5/10/15/20): "
    ))

    tip_amount = (tip_percentage / 100) * total_bill_amount

    if tip_amount < 0:
        print("Invalid Tip Amount")
        continue

    print("Tip Amount:", tip_amount)

    final_bill = total_bill_amount + tip_amount
    print("Final Bill:", final_bill)

    per_person = final_bill / number_of_people
    print("Each Person Should Pay:", per_person)

    # LAST ME Y/N PUCHENGE
    again = input("You calculate another bill? (y/n): ").lower()

print("Thank You!")
