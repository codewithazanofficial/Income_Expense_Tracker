import pandas as pd
import os
from datetime import datetime
os.chdir(r'C:\Users\us\desktop\Python\Project_6\expense')
class Analyzer:
    def __init__(self):
        try:
            self.df = pd.read_csv('data.csv')
        except Exception:
            print("File does not exist")
            self.df = pd.DataFrame()
            return
        self.A_Incomes = []
        self.A_Expense = []

        
        
        

    def view_balance(self):
        expense = self.df.loc[self.df["Type"] == "Expense", "Amount" ]
        self.total_expense = sum(expense)
        income = self.df.loc[self.df["Type"] == "Income", "Amount" ]
        self.total_income = sum(income)
        self.balance = self.total_income - self.total_expense
        return self.balance
    
    def view_total_income(self):
        income = self.df.loc[self.df["Type"] == "Income", "Amount" ]
        self.total_income = sum(income)
        return self.total_income
    
    def view_total_expense(self):
        expense = self.df.loc[self.df["Type"] == "Expense", "Amount" ]
        self.total_expense = sum(expense)

        return self.total_expense
    
    def month_wise_analysis(self):
        try:
            self.df = pd.read_csv('data.csv')
        except Exception:
            print("No Data is available for analysis")
            return None
        self.df["Date"] = pd.to_datetime(self.df["Date"], errors="coerce").dt.date
        self.df['month_year'] = pd.to_datetime(self.df['month_year']).dt.to_period('M')
        month_year = self.df["month_year"].drop_duplicates()
        for period in month_year:
                m_income = self.df.loc[(self.df["month_year"] == period) & (self.df["Type"] == "Income"), "Amount"]
                m_income = sum(m_income)
                self.A_Incomes.append(m_income)
        
        
        for period in month_year:
            m_expense = self.df.loc[(self.df["month_year"] == period) & (self.df["Type"] == "Expense"), "Amount"]
            m_expense = sum(m_expense)
            self.A_Expense.append(m_expense)
        Date = []
        for period in month_year:
    # Convert Period to timestamp
            period_ts = period.to_timestamp()

    # Format as "MonthName Year"
            m_n_y = period_ts.strftime("%B %Y")  
            Date.append(m_n_y)
        
        summary = pd.DataFrame({"Date" : Date, "Total_Income": self.A_Incomes, "Total_Expense":self.A_Expense})
        summary.to_csv('summary.csv', index=False)
        print(summary.to_string())

         
class IO_Analyzer(Analyzer):
    def __init__(self):
        super().__init__()
    
    def main(self):
        while True:
            print("""-------- Welcome to Personal Income & Expense Analyzer -----------
                1- Add Amount
                2- View Balance
                3- View Income
                4- View Expense
                5- Visualize month wise data
                6- Exit""")
            
            key = input("Enter Your Choice: ")

            if key == '1':
                self.add_transaction()
            elif key == '2':
                print(self.view_balance())

            elif key == '3':
                print(self.view_total_income())

            elif key == '4':
                print(self.view_total_expense())

            elif key == '5':
                self.month_wise_analysis()

            elif key == '6':
                break


    def add_transaction(self):
        while True:
            try:
                new_amount = input("Enter an Amount(Or enter exit to return to the main menu):")
                new_amount = int(new_amount)
                type_a = input("Enter the type of Amount i.e Income/Expense: ").strip().capitalize()
                if type_a != "Income" and type_a != "Expense":
                    print("The Type of Amount you added is invalid. You can only add Income/Expense as type of amount.")
                    continue

            except:
                if new_amount.lower() == 'exit':
                    break
                print("You have entered an invalid amount.")
                continue

            try:
                date = input ("Enter date: (MM/DD/YYYY)")
                date = datetime.strptime(date, "%m/%d/%Y").date()
                month_year = f"{date.month:02d}-{date.year}"

            except:
                print("You have entered an invalid date.The format of data is (MM/DD/YYYY)")
                continue
            new_transaction = {"Date":date,"Type":type_a,"Amount":new_amount, "month_year":month_year}
            self.df = pd.concat([self.df, pd.DataFrame([new_transaction])], ignore_index=True)    
            self.df.to_csv("data.csv", index=False )
            print(f"new_transaction = Date:{date}, Type:{type_a}, Amount:{new_amount}\nTransaction Added successfully")

test = IO_Analyzer()
test.main()
