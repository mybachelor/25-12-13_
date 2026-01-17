#注意先後順序，先定義，再呼叫
#函式:程式碼包裝在一個區塊中，想呼叫的時候可以呼叫
#def 函式名稱(參數名稱)
#    函式內部的程式碼
#    return#回傳none
#
#定義  先定義函式才能呼叫
def sayhello():
    print("123")#可以自行定義，def+函數名稱，(函式參數)
def say(msg):
    print(msg)
def apple(n,m):#用逗號隔開兩格參數
    result=n+m
    print(result)



#呼叫
#apple(5,10)
say(123456789)


#return用法
def app(a,b,c):
    print(a+b+c)
    return 777777  #return 資料 (資料可以加:數字，布林直，字串，列表，字典，物件(之後再教))

value=app(1,2,3)
print(value)





def say(helloworld):
    print(helloworld)
    return                   #重點是:在return之後假想一個value，也就是none   return value(代表一切)

#value=say(1234546789)
#print(value)


def k(n1,n2):
    print(n1*n2)
#value=k(2,5)
#print(value)

def bb(n3,n4):
    return(n3*n4)
#value=bb(1,3)*bb(4,6)*bb(7,9)#回傳值才能產生結果，不然我要不斷呼叫
#print(value)



















