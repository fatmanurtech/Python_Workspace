# Exercise 2

days_since_purchase = 20
item_price = 480
return_shipping_fee = 45

is_defective = True
is_opened = True
is_clearance = True
is_member = False

if days_since_purchase > 30:
    print('Return period expired:',0)
else:
    if is_defective:
        print('Defective item return:',item_price)
    else:
        if days_since_purchase <= 14 and is_opened == False and is_clearance == False:
            if is_member:
                print('Standard return approved:',item_price)
            else:
                print('Standard return approved:',item_price - return_shipping_fee)
        else:
            print('Standard return denied:',0)            