# Exercise 2
# 1 hour = 60 mins
# 1 min = 60 secs
# 1 hour = 3600 secs
# We have 9876 seconds
print(9876 % 60) # remaining secs
print((9876 - (9876 % 60)) / 60) # total mins
print(((9876 - (9876 % 60)) / 60) % 60) # remaining mins
print((((9876 - (9876 % 60)) / 60) - (((9876 - (9876 % 60)) / 60) % 60)) / 60) # full hours
