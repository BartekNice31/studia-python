# -*- coding: utf-8 -*-
"""
Created on Sat Oct 18 11:25:36 2025

@author: Bartłomiej
"""

import poetry
import os
import datetime as dt
import requests
import pandas as pd
print('WELCOME TO PROGRAM- PYTHON PROGRAMMING')
print('TASKS 1,2,3,4')
print('CURRENT PATH:')
print(os.getcwd())
print('TODAY IS:')
print(dt.datetime.now())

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

def logging_decorator(prefix):
    def decorator_func(func):
        def wrapper(*args,**kwargs):
            print(f"{prefix} at time at start, during calling a function: {func.__name__}")
            print(f"Time off logging: {dt.datetime.now()}")
            result=func(*args,**kwargs)
            print(f"{prefix} Logging at time at finish, after calling a function: {func.__name__}")
            print(f"Time off logging: {dt.datetime.now()}")
            return result
        return wrapper
    return decorator_func
@logging_decorator("Logging")
def open_url(url_path): 
    file_url=requests.get(url_path)
    response_code=requests.get(url_path)
    max_rows=2000
    max_columns=8
    if response_code.status_code==404:
        raise NotFoundError
    elif response_code.status_code==403:
        raise AccessDeniedError
    elif response_code.status_code==400:
        raise BadRequestError
    elif response_code.status_code==200:    
        print('URL CORRECT')   
        file_readed=file_url.content.decode("ISO-8859-1")
        lines_to_read=file_readed.splitlines() 
        for line in (lines_to_read):   
            yield([x for x in line.split(',') if x!='-'])   
        for line in (lines_to_read):   
            columns_readed=line.split(',') 
        yield([x for x in line.split(',') if x=='-'])

url_path='https://oleksandr-fedoruk.com/wp-content/uploads/2025/10/sample.csv'

lines_correct=[] 
sum_result=0
lines_sum_results=[]
average_result=0
lines_average_results=[]
line_to_file_values=''
lines_to_file_values=[]

line_to_file_missing_values=''
lines_to_file_missing_values=[]

counter_missing_values=0
for ou in open_url(url_path):
    if len(ou)==8:#musi być 8 kolumn, jeżeli nie ma to znaczy że jest tam conajmniej 1 myslnik
        #print(ou)
        #print('-'*30)
        for i in range(1,len(ou)):
            #print(float(ou[i]))
            sum_result=sum_result+float(ou[i])
            average_result=float(sum_result)/(7.0)
        lines_to_file_values.append('{},{},{}'.format(ou[0],sum_result,average_result))
        #print(line_to_file_values)
        #file.close()
        lines_sum_results.append(sum_result)
        lines_average_results.append(average_result)
    if len(ou)!=8:
        pass
        #print(ou[0])
        counter_missing_values=counter_missing_values+1
        line_to_file_missing_values='{}'.format(ou[0])
        for i in range(0,7):
            line_to_file_missing_values=line_to_file_missing_values+',{}'.format('-')
        #zapis linijki każdej 
        line_to_file_missing_values='{},'.format(counter_missing_values)+line_to_file_missing_values
        lines_to_file_missing_values.append(line_to_file_missing_values)
        
    sum_result=0.0
    average_result=0.0
    line_to_file_values=''
    line_to_file_missing_values=''

path_file_valuescsv='values.csv'
path_file_missingvaluescsv='missingvalues.csv'
    
print(os.getcwd())
file_to_values=open(path_file_valuescsv,mode='w')
for line_to_file_value in lines_to_file_values:
    file_to_values.write(line_to_file_value+'\n')
file_to_values.close()

del lines_to_file_missing_values[len(lines_to_file_missing_values)-1]
file_to_missing_values=open(path_file_missingvaluescsv,mode='w')
for line_to_file_missing_value in lines_to_file_missing_values:
    file_to_missing_values.write(line_to_file_missing_value+'\n')
file_to_missing_values.close()

#sprawdzenie, czy pliki istnieją w odpowiednim folderze
if os.path.isfile(path_file_valuescsv) and os.path.isfile(path_file_missingvaluescsv):
         print('FILES ARE EXISTING, EVERYTHING IS FINE')
else:
    if os.path.isfile(path_file_valuescsv)==False:
        print('File values.csv does not exist, check program')
    if os.path.isfile(path_file_missingvaluescsv)==False:
        print('File missingvalues.csv does not exist, check program')

#zapis do folderu 'pliki csv'- przez zmianę obecnej ścieżki metodą os.chdir()
try:
    os.chdir(os.getcwd()+r'\4 program\pliki csv')
    file_to_values=open(path_file_valuescsv,mode='w')
    for line_to_file_value in lines_to_file_values:
       file_to_values.write(line_to_file_value+'\n')
    file_to_values.close()

    del lines_to_file_missing_values[len(lines_to_file_missing_values)-1]
    file_to_missing_values=open(path_file_missingvaluescsv,mode='w')
    for line_to_file_missing_value in lines_to_file_missing_values:
        file_to_missing_values.write(line_to_file_missing_value+'\n')
    file_to_missing_values.close()

    #sprawdzenie, czy pliki istnieją w odpowiednim folderze- folder pliki csv
    if os.path.isfile(path_file_valuescsv) and os.path.isfile(path_file_missingvaluescsv):
         print('FILES ARE EXISTING, EVERYTHING IS FINE')
    else:
        if os.path.isfile(path_file_valuescsv)==False:
          print('File values.csv does not exist, check program')
        if os.path.isfile(path_file_missingvaluescsv)==False:
            print('File missingvalues.csv does not exist, check program')
except FileNotFoundError:
     print("File not found error")
