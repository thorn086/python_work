"""
Day 12 - Tkinter
my_restaurant application
"""
import os
from tkinter import *
import random
import datetime
from tkinter import filedialog, messagebox

#initialize tkinter
application = Tk()

operator = ''
food_price = [1.32, 1.65, 2.31, 3.22, 1.22, 1.99, 2.05, 2.65]
drink_price = [0.25, 0.99, 1.21, 1.54, 1.08, 1.10, 2.00, 1.58]
dessert_price = [1.54, 1.68, 1.32, 1.97, 2.55, 2.14, 1.94, 1.74]
##START OF MAIN FUNCTIONS##

#Calculator Functions
def clicked_button(character):
    global operator
    operator = operator + character
    calculator_display.delete(0, END)
    calculator_display.insert(END, operator)
def clear_calculator():
    global operator
    operator = ""
    calculator_display.delete(0, END)

def calculate():
    global operator
    result = str(eval(operator))
    calculator_display.delete(0, END)
    calculator_display.insert(END, result)
    operator = ''

#Food Items Checkboxes Functions
def review_check():
    #check food
    review_checked_items(food_variables, food_box, food_text)
    #check drink
    review_checked_items(drink_variables, drink_box, drink_text)
    #check dessert
    review_checked_items(dessert_variables, dessert_box, dessert_text)

def review_checked_items(variable_list, box_list, text_list):
   x = 0
   for _ in variable_list:
       if variable_list[x].get() == 1:
           box_list[x].config(state='normal')
           if box_list[x].get() == '0':
               box_list[x].delete(0, END)
           box_list[x].focus()
       else:
           box_list[x].config(state='disabled')
           text_list[x].set('0')
       x += 1
#Cost Tabulations Functions
def total_calculation():
    food_subtotal = calculate_subtotal(food_text, food_price)
    drink_subtotal = calculate_subtotal(drink_text, drink_price)
    dessert_subtotal = calculate_subtotal(dessert_text, dessert_price)

    invoice_subtotal = food_subtotal + drink_subtotal + dessert_subtotal
    state_taxes = 0.11 * invoice_subtotal
    overall_subtotal = invoice_subtotal + state_taxes

    food_cost_var.set(f"${food_subtotal:.2f}")
    drink_cost_var.set(f"${drink_subtotal:.2f}")
    dessert_cost_var.set(f"${dessert_subtotal:.2f}")
    subtotal_var.set(f"${invoice_subtotal:.2f}")
    tax_var.set(f"${state_taxes:.2f}")
    total_var.set(f"${overall_subtotal:.2f}")

#Cost helper function
def calculate_subtotal(text_list, price_list):
    subtotal = 0
    for i, unit in enumerate(text_list):
        subtotal = subtotal + (float(unit.get()) * price_list[i])
    return subtotal

#Create invoice function
def create_invoice():
    invoice_area.delete(1.0, END)
    invoice_number = f'N#{random.randint(1000, 9999)}'
    invoice_date = datetime.datetime.now().strftime('%m/%d/%Y')
    invoice_area.insert(END, f"Invoice Number: {invoice_number}\nInvoice Date: {invoice_date}\n\n")
    invoice_area.insert(END, "Items\t\tQuantity\tItems Cost\n")
    invoice_area.insert(END, f'-'*60+'\n')
    add_items_to_invoice(food_list, food_variables, food_text, food_price)
    add_items_to_invoice(drink_list, drink_variables, drink_text, drink_price)
    add_items_to_invoice(dessert_list, dessert_variables, dessert_text, dessert_price)
    invoice_area.insert(END, f'*'*60+'\n')
    invoice_area.insert(END, f'Food Subtotal:\t\t\t${food_cost_var.get()}\n')
    invoice_area.insert(END, f'Drink Subtotal:\t\t\t${drink_cost_var.get()}\n')
    invoice_area.insert(END, f'Dessert Subtotal:\t\t\t${dessert_cost_var.get()}\n')
    invoice_area.insert(END, f'-'*60+'\n')
    invoice_area.insert(END, f"Subtotal:\t\t\t${subtotal_var.get()}")
    invoice_area.insert(END, f"\nTax:\t\t\t${tax_var.get()}")
    invoice_area.insert(END, f"\nTotal:\t\t\t${total_var.get()}\n")
    invoice_area.insert(END, f'*'*60+'\n')
    invoice_area.insert(END, f"\n\nThank you for your business!")

#Invoice creation helper function
def add_items_to_invoice(items_list,variables_list, text_list, price_list):
    for i, item in enumerate(items_list):
        if variables_list[i].get() == 1:
            quantity = text_list[i].get()
            price = price_list[i]
            total = int(quantity) * price
            invoice_area.insert(END, f"{item}\t\t{quantity}\t${total:.2f}\n")

#Save invoice function
def save_invoice():
    invoice_info = invoice_area.get(1.0, END)
    file = filedialog.asksaveasfile(mode='w', defaultextension='.txt')
    if file:
        file.write(invoice_info)
        file.close()
        messagebox.showinfo("Your Invoice has been saved successfully!")

#Reset Invoice function
def reset_invoice():
    invoice_area.delete(1.0, END)
    for text in food_text:
        text.set('0')
    for text in drink_text:
        text.set('0')
    for text in dessert_text:
        text.set('0')

    for box in food_box:
        box.config(state=DISABLED)
    for box in drink_box:
        box.config(state=DISABLED)
    for box in dessert_box:
        box.config(state=DISABLED)

    for var in food_variables:
        var.set(0)
    for var in drink_variables:
        var.set(0)
    for var in dessert_variables:
        var.set(0)

    food_cost_var.set('')
    drink_cost_var.set('')
    dessert_cost_var.set('')
    subtotal_var.set('')
    tax_var.set('')
    total_var.set('')

#window size
application.geometry('1020x630+0+0')

#prevent the window from being resized
application.resizable(False,False)

#window background color
application.config(bg='black')

#window title
application.title("Darren's Spice Restaurant- invoicing system")

#Top Panel
top_panel = Frame(application, bd=7, relief='ridge', pady=5, padx=5)
top_panel.pack(side='top', fill='x')

#Top Panel Title Tag
title_tag = Label(top_panel, text="Invoicing System", fg='#FFFFFF',
                  font=('Doses', 58, 'bold'), bg='#1C86EE', width=22)
title_tag.grid(row=0, column=0, sticky="ew")
top_panel.grid_columnconfigure(0, weight=1)

#Left Panel
left_panel = Frame(application, bd=1, relief='raised')
left_panel.pack(side='left', fill='y', expand=True)

#Cost Panel
cost_panel = Frame(left_panel, bd=1, relief='flat',bg='azure4', pady=0, padx=50)
cost_panel.pack(side='bottom')

#Food Panel
food_panel = LabelFrame(left_panel, text="Food", font = ('Doses', 16, 'bold'),
                   bd=3, relief='groove', fg='azure4')
food_panel.pack(side='left', fill='y', expand=True)

#Drink Panel
drink_panel = LabelFrame(left_panel, text="Drink", font = ('Doses', 16, 'bold'),
                   bd=3, relief='groove', fg='azure4')
drink_panel.pack(side='left', fill='y', expand=True)

#Dessert Panel
dessert_panel = LabelFrame(left_panel, text="Dessert", font = ('Doses', 16, 'bold'),
                   bd=3, relief='groove', fg='azure4')
dessert_panel.pack(side='left', fill='y', expand=True)

#Right Panel
right_panel = Frame(application, bd=1, relief='flat',bg='black')
right_panel.pack(side='right', fill='y', expand=True)

#Calculator Panel
calculator_panel = Frame(right_panel, bd=1, relief='flat', bg='black')
calculator_panel.pack(fill='x')

#Invoice Panel
invoice_panel = Frame(right_panel, bd=1, relief='raised', bg='black')
invoice_panel.pack(fill='x')

#Button Panel
button_panel = Frame(right_panel, bd=1, relief='flat',bg='black')
button_panel.pack(fill='x')

#Product List
food_list =["Lamb", "Chicken", "Fish", "Rice", "Pasta", "Pizza", "Burger", "Noodles"]
drink_list = ["Water", "Coffee", "Juice", "Soda", "Beer1", "Beer2", "wine1", "wine2"]
dessert_list = ["Cake", "Ice Cream", "Pie", "Pudding", "Candy", "Chocolate", "Fruit", "Sweet"]

#Variables
food_variables = []
food_box = []
food_text =[]
drink_variables = []
drink_box = []
drink_text =[]
dessert_variables = []
dessert_box = []
dessert_text =[]

def items_creator(panel, items_list, variables_list, box_list, text_list):
    counter = 0

    #create checkbutton
    for item in items_list:
        variables_list.append('')
        variables_list[counter] = IntVar()
        check_button = Checkbutton(panel, text=item.title(), font=('Doses', 19, 'bold'),
                           onvalue=1, offvalue=0, variable=variables_list[counter],
                                   command=review_check)
        check_button.grid(row=counter, column=0, sticky=W)

    #create input box
        box_list.append('')
        text_list.append('')
        text_list[counter] = StringVar()
        text_list[counter].set('0')
        box_list[counter] = Entry(panel,
                                  font=('Doses', 19, 'bold'),
                                  bd=1,
                                  width=6,
                                  justify='right',
                                  state='disabled',
                                  textvariable=text_list[counter])
        box_list[counter].grid(row=counter, column=1, sticky=W)
        counter += 1

#Call items_creator function to build lists
items_creator(food_panel, food_list, food_variables, food_box, food_text)
items_creator(drink_panel, drink_list, drink_variables, drink_box, drink_text)
items_creator(dessert_panel, dessert_list, dessert_variables, dessert_box, dessert_text)

#Cost Labels and Field Variables
food_cost_var = StringVar()
drink_cost_var = StringVar()
dessert_cost_var = StringVar()
subtotal_var = StringVar()
tax_var = StringVar()
total_var = StringVar()
#Cost Labels and input fields
def cost_labels_and_input_fields(panel,variable_name,row_var,col_var, text_input_var):
    cost_label = Label(panel,
                       text = variable_name,
                       font=('Doses', 12, 'bold'),
                       fg='white',
                       bg='azure4'
                       )
    cost_label.grid(row=row_var,
                    column=col_var,
                    sticky=W)
    cost_text= Entry(panel,
                     font=('Doses', 12, 'bold'),
                     bd=1,
                     width=10,
                     state='readonly',
                     textvariable=text_input_var
                     )
    cost_text.grid(row=row_var,column=col_var+1, padx=37, sticky=W)
    return cost_label, cost_text
cost_labels_and_input_fields(cost_panel, "Food Cost", 1,0, food_cost_var)
cost_labels_and_input_fields(cost_panel, "Drink Cost", 2,0, drink_cost_var)
cost_labels_and_input_fields(cost_panel, "Dessert Cost", 3,0, dessert_cost_var)
cost_labels_and_input_fields(cost_panel, "Subtotal", 1,2, subtotal_var)
cost_labels_and_input_fields(cost_panel, "Tax", 2,2, tax_var)
cost_labels_and_input_fields(cost_panel, "Total", 3,2, total_var)

#Create Buttons
buttons_list=['Total','Invoice', 'Save', 'Reset']
created_buttons = []

button_counter = 0
for button in buttons_list:
    button = Button(button_panel,
                    text=button.title(),
                    font=('Doses', 14, 'bold'),
                    fg='azure4',
                    bg='white',
                    bd=1,
                    width=7,
                    highlightthickness=0
                    )
    created_buttons.append(button)
    button.grid(row=0,
                column=button_counter,
                padx=0,
                pady=0,
                sticky='nsew')
    button_panel.grid_columnconfigure(button_counter, weight=1)
    button_counter += 1

#Actions for Invoice Buttons
created_buttons[0].config(command= total_calculation)
created_buttons[1].config(command= create_invoice)
created_buttons[2].config(command= save_invoice)
created_buttons[3].config(command= reset_invoice)
#Invoice Area
invoice_area = Text(invoice_panel,
                    font=('Doses', 14, 'bold'),
                    bd=1,
                    width=30,
                    height=10
                    )
invoice_area.grid(row=0, column=0, sticky='nsew')
invoice_panel.grid_columnconfigure(0, weight=1)

#Calculator Area
calculator_display = Entry(calculator_panel,
                           bd= 1,
                           font=('Doses', 16, 'bold'),
                           width = 30)
calculator_display.grid(row=0, column=0, columnspan=4, sticky='ew')
calculator_buttons = ['7','8','9','+',
                      '4','5','6','-',
                      '1','2','3','*',
                      'CE','DEL','0','/']
stored_buttons =[]
my_row = 1
my_col = 0
for button in calculator_buttons:
    button = Button(calculator_panel,
                    text=button.title(),
                    font=('Doses', 16, 'bold'),
                    fg='azure4',
                    bg='white',
                    bd=1,
                    width=6,
                    highlightthickness=0
                    )
    stored_buttons.append(button)
    button.grid(row=my_row, column=my_col, padx=0, pady=0, sticky='nsew')
    calculator_panel.grid_columnconfigure(my_col, weight=1)
    if my_col == 3:
        my_row += 1
    my_col += 1
    if my_col == 4:
        my_col = 0

for button in stored_buttons:
    if button['text'] == 'Ce':
        button.bind('<Button-1>', lambda event: calculate())
    elif button['text'] == 'Del':
        button.bind('<Button-1>', lambda event: clear_calculator())
    else:
        button.bind('<Button-1>', lambda event: clicked_button(event.widget['text']))


#prevent the window from closing
application.mainloop()