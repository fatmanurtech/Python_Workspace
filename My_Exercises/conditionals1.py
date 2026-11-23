# Exercise 1

printer_online = True
print_minutes = 60

if printer_online == True:
    if print_minutes <= 30:
      print('Quick queue')
    elif 30 < print_minutes <= 60:
         print('Standard queue')
    elif print_minutes > 60:
        print('Staff approval required')
        
else:
    print('Printer unavailable')
    
   
