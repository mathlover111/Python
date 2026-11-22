import urllib request
addr = '你要開啟的網址'
#use with/as get website
with urllib.request.urlopen(addr) as response:
  print('網頁網址',response.geturl())
  print('網頁表頭',response.getheaders())
  print('伺服器狀態碼',response.getcode())
  drmaster = response.read() .decode('UTF-8')
print('網頁原始碼如下: ',drmaster)  
