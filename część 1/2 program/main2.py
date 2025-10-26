import poetry
import os
import datetime as dt
import requests
import pandas as pd 

class BadRequestError(Exception):
    def __init__(self):
        super().__init()
    def __str__(self):
        return "Code Error 400 Bad Reuest\n For more details, check codes responses in documentation reuests"
#[x for x in line.split(',') if x != '-']
class NotFoundError(Exception): 
    def __init__(self):
        pass
    def __str__(self):
        return "Code Error 404 Not Found \nFor more details, check codes responses in documentation reuests"
class AccessDeniedError(Exception): 
    def __str__(self): 
        return "Forbidden Error 403  Error. For more details, check codes responses in documentation reuests"

def open_url(url_path,file_path): 
    #url=url_path
    print('-'*30)
    print('URL:{}\n'.format(url_path))    
    print('status code: {}'.format(requests.get(url_path).status_code))
    print('-'*30) 
    
    #print(response_code.status_code)
    if requests.get(url_path).status_code==404:
        raise NotFoundError
    elif requests.get(url_path).status_code==403:
        raise AccessDeniedError
    elif requests.get(url_path).status_code==400:
        raise BadRequestError
    elif requests.get(url_path).status_code==200:
        print('URL CORRECT')
        file_url=requests.get(url_path)
        content_bytes=file_url.content 
        file=open(file_path,mode='wb') 
        file.write(content_bytes)
        file.close()
        print('FILE WRITING OPERATION DONE')

url_path='https://oleksandr-fedoruk.com/wp-content/uploads/2025/10/sample.csv'
file_path='latest.csv'

#zapis do folderu głównego
open_url(url_path,file_path)
print('is file exists:{}'.format(os.path.isfile(file_path)))
  

#do sprawdzenia kodów 403,404
url_path_403='https://mock.httpstatus.io/403'
url_path_404='https://mock.httpstatus.io/404'
#wywołanie błędu 403
try:
    open_url(url_path_403,file_path)
except Exception as e:
    print(e)
#wywołanie błędu 404
try:
    open_url(url_path_404,file_path)
except Exception as e:
    print(e)
try:    
    #zapis do folderu 1 program
    os.chdir(os.getcwd()+r'\2 program')
    print(os.getcwd())   
    open_url(url_path,file_path)
    print('is file exists:{}'.format(os.path.isfile(file_path)))
except FileNotFoundError:
     print("File not found error")
