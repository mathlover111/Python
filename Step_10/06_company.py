# -*- coding: utf-8 -*-
"""
開放平台XML格式資料擷取與應用
"""
import ssl
import urllib.request as ur
from bs4 import BeautifulSoup

url = "網址名稱"

# 建立略過憑證驗證的 context
ssl_context = ssl._create_unverified_context()

with ur.urlopen(url, context=ssl_context) as response:
    get_xml = response.read()

data = BeautifulSoup(get_xml, "xml")
field1 = data.find_all('月別')
field2 = data.find_all('上市公司-家數')
field3 = data.find_all('上市公司-資本額')
field4 = data.find_all('上櫃公司-家數')
field5 = data.find_all('上櫃公司-資本額')

csv_str = ""
for i in range(0, len(field1)):
    csv_str += "{},{},{},{},{}\n".format(
        field1[i].get_text(),
        field2[i].get_text(),
        field3[i].get_text(),
        field4[i].get_text(),
        field5[i].get_text()
    )

# 建議加上 encoding="utf-8-sig"，用 Excel 開啟中文 CSV 時比較不會亂碼
with open("company.csv", "w", encoding="utf-8-sig") as f:
    f.write(csv_str)

print("XML已寫入company.csv")
