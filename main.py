from datetime import datetime

print("==================")
print("PERSONAL EXPENSE TRAKER")
print("==================")
print("\n1.Add Income\n2.Add Expence\n3.View Transaction\n4.Show Balance\n5.Monthly Report\n6.Delete Transaction\n7.Exit")



information = []


def shodow_balance():

    print("\n---------------------------")
    print("VIEW BALANCE")
    print("---------------------------")

    total_income = 0
    total_expanse = 0

    for date in information:

        if date["type"] == "income":
            total_income += date["amount"]
        elif date["type"] == "expanse":
            total_expanse += date["amount"]

    balace = total_income - total_expanse

    print(f"Total income: {total_income}")
    print(f"Total expanse: {total_expanse}")
    print(f"current balance: {balace}")





while True:

    choose = int(input("\nChoose an option: "))



    #دریافت مبلغ درآمد
    def income():
        print("\n---------------------------")
        print("INCOME")
        print("---------------------------")

        quntity = int(input("Enter the number of range for income: "))

        for a in range(quntity):
            income_amount = int(input("\nEnter income amount: "))
            discription = input("Enter discription: ")

            date = {"type":"income","amount":income_amount,"discription":discription}

            information.append(date)

        print(information)

        print("Income added successfully!")



    #دریافت مبلغ هزینه 

    def expense():
        print("\n---------------------------")
        print("EXPENSE")
        print("---------------------------")

        quntity = int(input("Enter the number of range for expase: "))

        for a in range(quntity):
            expase_amount = int(input("\nEnter expanse amount: "))
            discription_ex = input("Enter discription: ")

            date = {"type":"expanse","amount":expase_amount,"discription":discription_ex}

            information.append(date)

        print(information)

        print("expase added successfully!")




    #مشاهده تراکنش ها
    def view_transaction():
        print("\n---------------------------")
        print("VIEW TRANSACTION")
        print("---------------------------")


        for index, date in enumerate(information,start=1):
            print(f"{index}. {date['type']}")
            print(f"Amount: {date['amount']}")
            print(f"Description: {date['discription']}")



#حذف تراکنش
    def delete_Transaction():
        print("\n---------------------------")
        print("DELTE TRANSACTION")
        print("---------------------------")

        number = int(input("Enter transaciton number to delete: "))
        
        if 1 <= number <= len(information):
            information.pop(number - 1)
            print("Delete successfuly!")
        else:
            print("Treansaction not found!")



        



    if choose == 1:
        income()
    elif choose == 2:
        expense()
    elif choose == 3:
        view_transaction()
    elif choose == 4:
        shodow_balance()
    elif choose == 6:
        delete_Transaction()
    elif choose == 7:
        print("Exit to apps!")
        exit()
    else:
        print("comming soon..")
        break

