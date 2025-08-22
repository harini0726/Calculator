a=int(input())
b=int(input())
c=input("enter the operation: +-/*")
if c=="+":
  print(a+b)
elif c=="-":
  print(a-b)
elif c=="*":
  print(a*b)
elif c=="/":
  print(a/b)
else:
  print("enter a valid operation")
