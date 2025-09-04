#Let's create a function total_calc() that helps us calculate and print out the total amount paid at a restaurant. Given a bill amount and the percentage of the bill amount you decide to pay us a tip (tip_perc ), this function calculates the total amount you should pay.
def total(bill,tipper):
    totalam=bill+(tipper/100*bill)
    print("plese pay",totalam)
bill=input("Enter the amount of the bill that you want to pay")
tipper=input("Enter the amout ot percentage of the bill that you want")
total=bill,tipper