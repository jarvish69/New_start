a=int (input ("enter a number : "))
if a >100 and a>0:
    print("invalid grade only 0-100 are allowed")
elif a>=90:
    print("A")
elif a>=80:
    print("B")
elif a>=70:
    print("c")
elif a>=60:
    print("just pass")
elif a<60:
    print("fail")
else:
    print("invalid input ")