#1
for qol in range(1 ,21 ,1):
    if qol==16:
        break
    print(qol)
#2
for qol in range(5):
    son=int(input("Son kiriting:"))
    if qol>0:
        print("Siz musbat son kiritdingiz!")
    else:
        continue
#3
text=input("Matnni yozing: ")
text1= "bvgdjzyklmnpqrstfxhshchng"
for qol in text:
    if qol in text1:
        print(qol,end=(" "))
print()
#4
for qol in range(5):
    son=int(input("Sonni kiriting: "))
    if son%7:
        print("7 ga bolinadigan son", son)
        break
#5
list=[1,4,7,-9,3]
for qol in list:
    if qol<0:
        print("Manfiy son", qol)
        break

