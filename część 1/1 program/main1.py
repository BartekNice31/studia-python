import poetry
import os
import datetime as dt
import requests
import pandas as pd
print(os.getcwd())
print(dt.datetime.now())

def open_url(url_path,file_path): 
    file_url=requests.get(url_path)
    response_code=requests.get(url_path)
    readed_lines=[]
    print(response_code)
    
    if response_code.status_code==200:
            print('URL CORRECT') 
            content_bytes=file_url.content
            file=open(file_path,mode='wb') 
            file.write(content_bytes)
            file.close()
              
url_path='https://oleksandr-fedoruk.com/wp-content/uploads/2025/10/sample.csv'
file_path='latest.csv'

#zapis do folderu głównego
open_url(url_path,file_path)
print('is file exists:{}'.format(os.path.isfile(file_path)))
try:
    #zapis do folderu 1 program
    os.chdir(os.getcwd()+r'\1 program')
    print(os.getcwd())     

    open_url(url_path,file_path)
    print('is file exists:{}'.format(os.path.isfile(file_path)))
except FileNotFoundError:
     print("File not found error")
