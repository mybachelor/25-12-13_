
n=2
while n<20:
    print("變數n的資料是:",n)
    n+=2                    #注意這行要空格 #如果有無限多control+c停止

for v in [2,5,4,8,10,11]:
    print("逐一取得列表中的資料",v)#注意這行要空格

for v in "banana":
    print("逐一取得列表中的資料",v)#注意這行要空格


#下面兩個意義相同#可以使用range來代替中括號#當然不包括(3)這個數字
for b in range(3):
    print("逐一取得列表中的資料",b)#注意這行要空格
    for b in [0,1,2]:
     print("逐一取得列表中的資料",b)#注意這行要空格

#累加
m=1
sum=0
while m<=100:
    sum=sum+m
    #print(sum)
    m+=1
print(sum)























