#預設資料
def say(n1="123"):#n1是可被替換的，預設是123，不預設就自己帶入
    print(n1)

#say("hellofunction")#不預設
#say()#預設

#名稱對應
def lkk(x,y):
    print(x*y)
#lkk(y=23,x=32)
#lkk(32,23)#我可以自己訂我想呼叫的值

#任意長度參數
def ham(*j):#無限參數以tuple 資料形態處理   tuple為資料列表
    for j in j:
       
       print(j)
       

#ham(1,2,3,4,5,6,7,89,9)




def average(*aver):
    sum=0
    for a in aver:
        print(sum/len(aver))
        sum=sum+a
        #print(sum/len(aver))

average(1,2,3,4,5,6,7,8,9,10)










for b in [12,13,14,15,16]:
    b+=2
    #print(b)
print(b)


































