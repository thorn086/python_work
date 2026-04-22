"""
scaper the look at multiple pages at a time
"""

import bs4
import requests

#Create a url without a page number
BASIC_URL = 'https://books.toscrape.com/catalogue/page-{}.html'

#List of 4 or 5 Star ratings
high_rating_titles = []

for page in range(1, 51):
    url = BASIC_URL.format(page)
    RESULT = requests.get(url)
    soup = bs4.BeautifulSoup(RESULT.text, 'html.parser')
    #Select the ratings
    books = soup.select('.product_pod')

    for book in books:
        if len(book.select('.star-rating.Four')) != 0 or len(book.select('.star-rating.Five')) != 0:
            book_title = book.select_one('a')[1]['title']
            high_rating_titles.append(book_title)

#show 4 or 5 star titles
for b in high_rating_titles:
    print(b)






