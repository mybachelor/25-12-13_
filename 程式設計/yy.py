#隨機
import random
dataone=random.choice([1,2,3,4,5,6,7,8,9,10])#選一個資料隨機

datatwo=random.sample([10.5,11.1,11,12,13,14,15,16,17,18,19,20],3)#選六筆隨機

print(dataone,datatwo)


#隨機調換順序
app=[14,23,25,2627,5,6,]
random.shuffle(app)
   #調換在[]中的數字


#隨機亂數
bpp=random.random()
      #選0到1之間的數

cpp=random.uniform(0.0,1.0)
            

#常態分配亂數
dpp=random.normalvariate(0,5)
print(app,bpp,cpp,dpp)




#載入統計模組
import statistics

ran=statistics.mean([0.1,0.5,0.78,0.89,1.01])
ranone=statistics.median([1,2,3,4,5,6,7,8,9,20,30,45,632])
rantwo=statistics.stdev([1,2,3,4,5,6,7,8,9,20,30,45,632])






















































