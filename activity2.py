actualcost = float(input("please enter the actual price"))
saleamount = float(input("please enter the sales account"))
if(saleamount > actualcost):
   amount = saleamount - actualcost
   print("total profit = {0}".format (amount))
else:
   print("no profit !!!!")