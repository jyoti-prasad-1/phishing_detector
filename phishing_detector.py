#---------------------------------------------------------------------------------------
# Name:        module1
# Purpose:
#
# Author:      DELL
#
# Created:     18-06-2026
# Copyright:   (c) DELL 2026
# Licence:     <your licence>
#---------------------------------------------------------------------------------------

suspicious_keywords = [
"urgent",
"suspended",
"verify your account",
"click here",
"password",
"bank",
"limited time",
"winner",
"update your account",
"claim prize",
"lucky",
"immediately",

]

email_text = input("paste  email content:\n").lower()

score = 0

for keyword in suspicious_keywords:
   if keyword in email_text:
    score += 1

print("\nAnalysis result")

if score == 0:
    print("Low phishing risk")

elif score <= 2:
    print("Moderate phishing risk")

else:
    print("High phishing risk")

print("suspicious keywords detected:", score)








