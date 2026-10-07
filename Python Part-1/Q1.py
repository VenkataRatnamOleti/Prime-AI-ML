# n = int(input(''))
# i = 1
# while i<=n:
#     if i%15 == 0:
#         print("FizzBuzz")
#     elif i%3==0:
#         print("Fizz")
#     elif i%5==0:
#         print("Buzz")
#     else:
#         print(i)
#     i+=1


    # 3 = Fizz
    # 5 = Buzz
    # 15 = FizzBuzz

# day = int(input())
# day = day%7
# if day == 1:                #8 15 22 29
#     print("Monday")
# elif day == 2:              #9 16 23 30
#     print("Tuesday")
# elif day == 3:              #10 17 24 31
#     print("Wednesday")
# elif day == 4:#11 18 25
#     print("Thursday")
# elif day == 5: 
#     print("Friday")
# elif day == 6:
#     print("Saturday")
# elif day == 0: #
#     print("Sunday")
# else:
#     print("Invalid Day")



# 100
units = int(input("Enter Units:"))
taxTotal = 100
#
if units <= 100:
    taxTotal += 5*units
if units > 100 and units <= 300:
    taxTotal += (100*5)+(8*(units-100))
if units > 300 and units <= 500:
    taxTotal += (100*5)+(8*200)+(10*(units-300))
if units > 500 and units <= 1000:
    taxTotal += (100*5)+(8*200)+(10*200)+(12*(units-500))
if units > 1000:
    taxTotal += (100*5)+(8*200)+(10*200)+(12*500)+(15*(units-1000))

print(taxTotal)

