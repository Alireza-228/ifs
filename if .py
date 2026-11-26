# -*- coding: utf-8 -*-
"""
Created on Wed Nov 11 14:23:59 2026

@author: GostarNetwork
"""

# if


# شرط if

age = 22
if age >= 18:
    print("بزرگسال")
else:
    print("کمتر از 18 سال")


score = 17

if score >= 18:
    print("عالی")
elif score >= 12:
    print("قبول")
else:
    print("مردود")

print("------------------------------------")



age = int(input("evter your name :"))


if age < 18:
    print("sallam bache")
if age >= 30:
    print("salam mosen")

print("------------------------------")


sen = int(input("enter your name: "))

if sen < 18 :
    print("salam bache")
elif sen < 40 :
    print("salam miyansal")
elif sen < 90 :
    print("salam mosen")
elif sen < 150 :
    print("wow")
else :
    print("bikhiyal")
    
print("----------------------------------------")



action = "soot"

scors = 0

if action == "shoot" :
    print("oh shoot kard")
elif action == "pass" :
    print("pass dad be dostesh")
elif action == "gool" :
    print("gooooool")
    scors += 1
else :
    print("che kardi")

if scors > 0 :
    print(f"win {scors}")
    
else:
     print("bazi badi bood")
     
print("------------------------------")

number = int(input("enter your number :"))

if number %2 == 0 :
    print("even")
else:
    print("odd")
