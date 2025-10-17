text=input("enter a value")
reversed_text=""
for i in text:
    reversed_text=i+reversed_text
if(text==reversed_text):
     print("pallindrome")
else:
     print("not pallindrome")
