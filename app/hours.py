#This is the function for how many hours is the cafeteria open
#For our case the cafeteria is open between 7 in the morning to 10 at the night
#That means that the cafeteria is open for 15 hours a day

def is_open(hour):
 if hour <0 or hour>=24:
    return False
 elif hour>=7 and hour<22:
    return True
 else:
    return False

#We created a function that checks if the cafeteria is open at 24 hours of the day.

#Examples that the function works correctly:
#print(is_open(14)) #True
#print(is_open(7)) #True
#print(is_open(22)) #False