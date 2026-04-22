workers_name = input("What is your name?")
sales_this_month = float(input(f"What was your total sales this month? (No commas, or decimals needed {workers_name})"))
total_commission = round((sales_this_month * 0.13), 3)
print(f'Thank you so mush for your sales this month, {workers_name}!\nYour total sales this month was: ${sales_this_month:.2f}, for a total commission of ${total_commission:.2f}.\nCongratulations!')