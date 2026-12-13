#Bank CSV Dashboard
import csv
import sys
import subprocess
import matplotlib.pyplot as plt
from InquirerPy import inquirer
from categories import EXPENSE_CATEGORIES, INCOME_CATEGORIES



class Statement:
    def __init__(self, filename, money = 0, income = 0, expenses = 0):
            self._filename = filename
            self._money = money
            self._income = income
            self._expenses = expenses


    def money_rn(self):
        self._money = 0
        with open(self._filename, "r") as file:
            reader = csv.DictReader(file, delimiter = ";")
            for row in reader:
                self._money = self._money + float((row["Amount"]).replace(",","."))
        return self._money

    def income_rn(self):
        self._income = 0
        with open(self._filename, "r") as file:
            reader = csv.DictReader(file, delimiter = ";")
            for row in reader:
                if not row["Amount"].startswith("-"):
                    self._income = self._income + float((row["Amount"]).replace(",","."))

        return self._income

    def expenses_rn(self):
        self._expenses = 0
        with open(self._filename, "r") as file:
            reader = csv.DictReader(file, delimiter = ";")
            for row in reader:
                if row["Amount"].startswith("-"):
                    self._expenses = self._expenses + float((row["Amount"]).replace(",","."))

        return self._expenses







def main():
    filename = getcsv()
    categorize(filename, 1)
    s = Statement("new_file1.csv")
    while True:
        action = inquirer.select(
        message="How would you like to proceed?",
        choices=[
            {"name": "Show Net Balance", "value": "money_rn"},
            {"name": "Show Income", "value": "income_rn"},
            {"name": "Show Expenses", "value": "expenses_rn"},
            {"name": "Show Chart", "value": "0"},
            {"name": "Import another CSV", "value": "1"},
            {"name": "Exit", "value": "2"}
        ],
        ).execute()
        if action == "2":
            sys.exit("Bye")


        elif action == "0":
            Pie(1, "CSV Nr.1")

        elif action == "1":
            filename2 = getcsv()
            categorize(filename2, 2)
            s = Statement("new_file2.csv")
            while True:
                action = inquirer.select(
                message="How would you like to proceed?",
                choices=[
                    {"name": "Show Net Balance", "value": "money_rn"},
                    {"name": "Show Income", "value": "income_rn"},
                    {"name": "Show Expenses", "value": "expenses_rn"},
                    {"name": "Show Percentages", "value": "0"},
                    {"name": "Find Subscriptions", "value": "1"},
                    {"name": "Show Pie", "value": "2"},
                    {"name": "Exit", "value": "3"}
                ],
                ).execute()
                if action == "0":
                    percentage()
                elif action == "1":
                    subscription()
                elif action == "2":
                    Pie(2, "CSV Nr.2")
                elif action == "3":
                    sys.exit("Bye")
                else:
                    y = getattr(s, action)
                    print(round(y(), 2))
        else:
            x = getattr(s, action)
            print(round(x(), 2))


def subscription():
    subs = []
    with open("new_file1.csv", "r") as file, open("new_file2.csv", "r") as file2:
        reader = csv.DictReader(file, delimiter = ";")

        for row in reader:
            amount1 = float(row["Amount"].replace(",", "."))
            file2.seek(0)
            reader2 = csv.DictReader(file2, delimiter = ";")
            for row2 in reader2:
                amount2 = float(row2["Amount"].replace(",", "."))
                if amount1 < 0 and amount2 < 0:
                    if ((row["Amount"])) == ((row2["Amount"])) and ((row["Payee"])) == ((row2["Payee"])):
                        sub = row["Payee"] + ": " + row["Amount"]
                        if sub not in subs:
                            subs.append(sub)
    for sub in subs:
        print(sub)




def percentage():
    THRESHOLD = 150
    income = {}
    expenses = {}
    income2 = {}
    expenses2 = {}
    with open("new_file1.csv", "r") as file:
        reader = csv.DictReader(file, delimiter = ";")
        for row in reader:
            if row["Amount"].startswith("-"):
                if row["categories"] not in expenses:
                    expenses[row["categories"]] = round(float((row["Amount"]).replace(",",".")), 2)
                else:
                    expenses[row["categories"]] = round(expenses[row["categories"]] + float((row["Amount"]).replace(",",".")), 2)


            else:
                if row["categories"] not in income:
                    income[row["categories"]] = round(float((row["Amount"]).replace(",",".")), 2)
                else:
                    income[row["categories"]] = round(income[row["categories"]] + float((row["Amount"]).replace(",",".")), 2)


        with open("new_file2.csv", "r") as file:
            reader = csv.DictReader(file, delimiter = ";")
            for row in reader:
                if row["Amount"].startswith("-"):
                    if row["categories"] not in expenses2:
                        expenses2[row["categories"]] = round(float((row["Amount"]).replace(",",".")), 2)
                    else:
                        expenses2[row["categories"]] = round(expenses2[row["categories"]] + float((row["Amount"]).replace(",",".")), 2)


                else:
                    if row["categories"] not in income2:
                        income2[row["categories"]] = round(float((row["Amount"]).replace(",",".")), 2)
                    else:
                        income2[row["categories"]] = round(income2[row["categories"]] + float((row["Amount"]).replace(",",".")), 2)



    print("Income:")
    printed = 0
    for keys in income:
        if keys in income2:
            if income[keys] == 0:
                continue
            change = round((income2[keys] / income[keys] - 1) * 100, 2)
            if change > 0:
                print(keys + " increased by " + str(change) + "%")
                printed += 1
            elif change < 0:
                print(keys + " decreased by " + str(abs(change)) + "%")
                printed += 1
        else:
            print(keys + " is gone")
            printed += 1

    for keys in income2:
        if keys not in income:
            print(keys + " is new")
            printed += 1

    if printed == 0:
        print("no noticeable changes")


    print("")
    print("Expenses:")
    printed = 0
    for keys in expenses:
        if keys in expenses2:
            if expenses[keys] == 0:
                continue
            change = round((expenses2[keys] / expenses[keys] - 1) * 100, 2)
            if change > THRESHOLD:
                print(keys + " increased by " + str(change) + "%")
                printed += 1
        else:
            print(keys + " is gone")
            printed += 1

    for keys in expenses2:
        if keys not in expenses:
            print(keys + " is new")
            printed += 1

    if printed == 0:
        print("no noticeable changes")


def Pie(a, name):
    income = {}
    expenses = {}
    with open(f"new_file{a}.csv", "r") as file:
        reader = csv.DictReader(file, delimiter = ";")
        for row in reader:
            if row["Amount"].startswith("-"):
                if row["categories"] not in expenses:
                    expenses[row["categories"]] = round(float((row["Amount"]).replace(",",".")), 2)
                else:
                    expenses[row["categories"]] = round(expenses[row["categories"]] + float((row["Amount"]).replace(",",".")), 2)


            else:
                if row["categories"] not in income:
                    income[row["categories"]] = round(float((row["Amount"]).replace(",",".")), 2)
                else:
                    income[row["categories"]] = round(income[row["categories"]] + float((row["Amount"]).replace(",",".")), 2)

    categoryincome = list(income.keys())
    valueincome = list(income.values())
    categoryexpenses = list(expenses.keys())
    valueexpenses = list(expenses.values())
    fixxedexpenses = []
    for row in valueexpenses:
        if row < 0:
            fixxedexpenses.append(-row)



    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 8))
    fig.suptitle(name)
    pie1 =ax1.pie(valueincome)
    pie2 = ax2.pie(fixxedexpenses)
    ax1.pie_label(pie1, categoryincome, distance=1.1)
    ax1.pie_label(pie1, valueincome, distance=0.75)
    ax2.pie_label(pie2, categoryexpenses, distance=1.1)
    ax2.pie_label(pie2, valueexpenses, distance=0.75)
    ax1.set(title="Income")
    ax2.set(title="Expenses")
    plt.tight_layout()
    plt.savefig("chart.png")
    plt.close()
    subprocess.run(["code", "chart.png"])




def getcsv():
    required = {"Payee", "Description", "Amount"}
    while True:
        inp = input("import CSV file: ").strip()
        if not inp.endswith(".csv"):
            print("Not a CSV file")
            continue

        try:
            with open(inp, "r") as file:
                reader = csv.DictReader(file, delimiter=";")
                if not reader.fieldnames:
                    print("CSV file is empty")
                elif not required.issubset(reader.fieldnames):
                    print("Invalid CSV format: must use ';' delimiter and contain Payee, Description, and Amount columns")
                else:
                    return inp
        except FileNotFoundError:
            print("File does not exist")


def categorize(n, a):



    with open(n, "r") as file, open(f"new_file{a}.csv", "w", newline ="") as analysis:
        reader = csv.DictReader(file, delimiter=";")

        fieldnames = reader.fieldnames + ["categories"]
        writer = csv.DictWriter(analysis, fieldnames = fieldnames, delimiter=";")

        writer.writeheader()

        for row in reader:

            row["categories"] = determine_categorie(row["Payee"], row["Description"], row["Amount"])
            writer.writerow(row)
        print("Finished Categorizing")


def determine_categorie(payee, description, amount):

    payee_lower = payee.lower()
    description_lower = description.lower()


    if amount.startswith("-"):
        for key in EXPENSE_CATEGORIES:
            for keyword in EXPENSE_CATEGORIES[key]:
                if keyword in payee_lower or keyword in description_lower:
                    return key
    else:
        for key in INCOME_CATEGORIES:
            for keyword in INCOME_CATEGORIES[key]:
                if keyword in payee_lower or keyword in description_lower:
                    return key


    return "other"















if __name__ == "__main__":
    main()
