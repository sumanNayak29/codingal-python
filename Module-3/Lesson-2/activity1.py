def total_calc(bill_amount,tip_perc):
#define function to calculate the tip on bill
  total = bill_amount*(1 + 0.01*tip_perc)
  total = round(total,2)
  print(f"Please pay ${total}")


# specify only bill_amount
# default value of tip percentage is used

total_calc(150,20)
total_calc(150,10)
total_calc(200,15)
total_calc(120,10)
