import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date
MAX_TICKETS = 5
CHILD_PRICE = 7.50
ADULT_PRICE = 10.50
SENIOR_PRICE = 6.50
CREDIT_SURCHARGE = 0.05
PAYMENT_TYPES = ("cash", "credit")
#data lisis
all_names = []
all_ticket_costs = []
all_surcharges = []

tickets_sold = 0


#functions


def show_instructions():
    messagebox.showinfo("instrustions",'''
For each ticket holder enter...
-   Their name
-   Their age
-   The payment method (cash/credit)

The program will record the ticket sale and calculate the ticket cost (and the profit).

Once you have either sold all the tickets or entered the exit code ("xxx"), the program will display the ticket sales info and write the data to a text file.

It will also choose one lucky ticket holder who wins the draw (their ticket is free).
    ''')
def end_program():
    print_to_file(all_names, all_ticket_costs, all_surcharges)
    root.destroy()

def save_to_file(output):
    file = open("ticket_data.txt", "w")
    file.write(output)
    file.close()

def to_currency(x):
    return "${:.2f}".format(x)

def make_statement(statement, decoration):
    return f"{decoration *3} {statement} {decoration * 3}"


def print_to_file(all_names, all_ticket_costs, all_surcharges):
    total_tix_sold = len(all_names)
    total_profit = 0
    total_surcharge = 0
    total_paid = 0
    total_collected = 0

    today = date.today()
    heading = make_statement(f"Movie Fundraiser Ticket data for {today}", "*")
    output = heading + "\n"

    output += make_statement("Ticket Details", "-") + "\n"
    output += "\nName   |    Ticket Cost   |    Surcharge   |    Profit\n"
    output += "-" * 55 + "\n"

    for i in range(total_tix_sold):
        profit = 0
        total_surcharge += all_surcharges[i]
        total_paid = all_ticket_costs[i] + all_surcharges[i]
        total_collected += total_paid

        if all_ticket_costs[i] == 10.5:
            profit = 5.5
        elif all_ticket_costs[i] == 7.5:
            profit = 2.5
        else:
            profit = 1.5

        total_profit += profit

        output += f"{all_names[i]:<11} {to_currency(all_ticket_costs[i]):<14} {to_currency(all_surcharges[i]):<12} {to_currency(total_paid):<10} {to_currency(profit)}\n"

    output += "Total Profit: " + to_currency(total_profit) + "\n"
    output += "Total paid: " + to_currency(total_collected) + "\n"

    save_to_file(output)









def check_age(age):
    #checks the input in the age box, makes sure its valid, and sorts into a price
    try:
        new_age = int(age)
    except ValueError:
        messagebox.showerror("Error", "Please enter an integer (i.e. a number which doesn't have a decimal).")
        return -1
    
    if new_age < 12:
        messagebox.showerror("Error", "This customer is too young for a ticket.")
        return -1
    elif new_age > 125:
        messagebox.showerror("Error", "Please enter a realistic age")
        return-1
    elif new_age < 16:
        return CHILD_PRICE
    elif new_age < 65:
        return ADULT_PRICE
    elif new_age <125:
            return SENIOR_PRICE
    else:
        return -1

def submit_ticket():
    #submit ticket button, collects what was in the boxes and makes sure they are full, checks if max tickets have been reached, adds to max tickets
    global tickets_sold
    name = name_entry.get().strip()
    pay_method = pay_method_box.get()
    age = age_entry.get().strip()
    if tickets_sold >= MAX_TICKETS:
        messagebox.showinfo("Full", "All tickets have been sold.")
        return
    if name == "":
        messagebox.showerror("Error", "Please enter your name.")
        return
    ticket_price = check_age(age)

    if ticket_price == -1:
        return

    all_names.append(name)
    all_ticket_costs.append(ticket_price)

    if pay_method == PAYMENT_TYPES[0]:
        all_surcharges.append(0)
    else:
        all_surcharges.append(ticket_price * CREDIT_SURCHARGE)
    tickets_sold += 1
    name_entry.delete(0, tk.END)
    age_entry.delete(0, tk.END)
    pay_method_box.current(0)



# GUI
root = tk.Tk()
root.title("Mini-Movie Fundraiser")
root.geometry("300x300")

title_label = ttk.Label(
    root,
    text="Mini-Movie Fundraiser",
    font=("Verdana", 18, "bold")
)
title_label.grid(row=0, column=0, columnspan=2, pady=10)
#NAME BOX
ttk.Label(root, text="Name:").grid(row=1, column=0, sticky="e")
name_entry = ttk.Entry(root, width=25)
name_entry.grid(row=1, column=1)
#AGE BOX
ttk.Label(root, text="Age:").grid(row=2, column=0, sticky="e")
age_entry = ttk.Entry(root, width=15)
age_entry.grid(row=2, column=1)
#PAYMENT METHOD
ttk.Label(root, text="Payment Method:").grid(
    row=3,
    column=0,
    sticky="e"
)

pay_method_box = ttk.Combobox(
    root,
    values=["cash", "credit"],
    state="readonly"
)
pay_method_box.grid(row=3, column=1)
pay_method_box.current(0)
#SUBMIT BUTTON
submit_btn = ttk.Button(root, text="Submit Ticket", command=submit_ticket)
submit_btn.grid(row=4, column=0, pady=10)
#FINISH BUTTON
finish_btn = ttk.Button(root, text="Finish", command=end_program)
finish_btn.grid(row=4, column=1, pady=10)
instructions_btn = ttk.Button(
    root,
    text="Instructions",
    command=show_instructions
)
instructions_btn.grid(row=5, column=0, columnspan=2, pady=5)

root.mainloop()

