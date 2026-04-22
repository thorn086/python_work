'''
Program to find files in a path
'''

import re
import os
import time
import datetime
from pathlib import Path
import math

start = time.time()
PATH = '/Users/darrenrose/Desktop/python_work/Day_9/My_Big_Directory'
MY_PATTERN = r'N\D{3}-\d{5}'
today = datetime.date.today()
numbers_found =[]
files_found = []


def find_number(file, pattern):
    '''
    :param file: file to be passed
    :param pattern: pattern matching N,3 letters - 5 numbers Nuit-12345
    :return: return the matching file or blank
    '''
    with open(file, 'r', encoding= 'utf-8') as new_file:
        text = new_file.read()
    if re.search(pattern, text):
        return re.search(pattern, text)
    return ''



def create_list():
    '''
    creates two arrays files found and numbers found while looking through the path specified
    :return: returns results found
    '''
    for folder, _, file in os.walk(PATH):
        for a in file:
            result = find_number(Path(folder, a), MY_PATTERN)
            if result != '':
                numbers_found.append(result.group())
                files_found.append(a.title())


def show_all():
    '''
    Heading and for loop that lookes at the file array and then matches the results
    group based on the index of the file
    :return: a printout table with date, duration, and found files titles and serial number
    '''
    index = 0
    print('-'* 50)
    print(f'Search date: {today.month}/{today.day}/{today.year}\n')
    print('FILE\t\t\tSERIAL NO.')
    print('-'*4+'\t\t\t'+'-'*10)
    for file in files_found:
        print(f'{file}\t{numbers_found[index]}')
        index +=1
    print('\n')
    print(f'Numbers Found: {len(numbers_found)}')
    end = time.time()
    duration = math.ceil(end - start)
    print(f'Files found in: {duration} seconds')


# function calls to start the program
create_list()
show_all()
