#break終止
n=1

while n<10:
    if n==5:
       break
    #print(n)#這行結果:1.2.3.4
    n+=1
    #print(n)#這行結果:2.3.4.5
print("最後的:",n)#這行結果:5

#continue強制進入下一圈
for v in [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]:
    if v%2==0:
       continue#只要滿足if條件強制跳過
    #print(v)#1.3.5.7.9.11.13.15被跳過的數
    v+=1
    #print(v)#2.4.6.8.10.12.14.16這段程式強制跳過的結果
print(v)



a=0
for b in [0,1,2,3,4,5,6]:
     if b%2==0:
         continue
     #print(b)
     a+=1
#print(a)













