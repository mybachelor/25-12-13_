#單存的造訪網站
import urllib.request as request
web="https://www.ntu.edu.tw/"
with request.urlopen(web) as response:
    app=response.read().decode("utf-8")#取得該網站的原始碼
print(app)









#從網站上取得資料
#import urllib.request as request
#import json
#web="https://data.taipei/api/v1/dataset/ad34014e-f6a8-4c5b-987d-94d81ee29298?scope=resourceAquire"
#with request.urlopen(web) as response:
#    app=json.load(response)
#print(app)




#抓到資料後的處理
#data= ["result"],["results"]

#print(data)
#for company in data:
#    print(company["主辦單位"])