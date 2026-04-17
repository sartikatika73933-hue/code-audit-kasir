print("kasir")

t=0
while True:
    x=input()
    y=input()
    z=input()
    t=t+int(y)*int(z)
    print(int(y)*int(z))
    k=input()
    if k=="n":
        break

print(t)

u=input()
if int(u)>=t:
    print(int(u)-t)
else:
    print("kurang")