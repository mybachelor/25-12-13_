#L6 if邏輯
x=input("請輸入數字:")
#x=(1.5)
x=int(x)



if x>200:                #x>200是布林值
    print("大於200")     #一定要按tab鍵空格
elif   x>100:
    print("大於100")
else:
    print("小於100")


#單純的布林值
if True:
    print("執行")
else:
    print("不執行")

#四則運算
x=int(input("請輸入數字:"))
y=int(input("請輸入數字:"))
z=input("請輸入符號:+、-、*、/:")

if z=="+":       #==意思是如果z=+產生true布林值
    print(x+y)
elif z=="-":
    print(x-y)
elif z=="*":
    print(x*y)
elif z=="/":
    print(x/y)
else:
    print("no")
kl= 1==1
print(kl)

