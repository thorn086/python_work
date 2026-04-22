import bs4
import requests

RESULT = requests.get('https://www.videoschool.com/photography/', headers={"User-Agent": "curl"})

SOUP = bs4.BeautifulSoup(RESULT.text, 'html.parser')

IMAGES = SOUP.select('.img-responsive')
for i in range(len(IMAGES)):
    IMAGE1 = requests.get(IMAGES[i]['src'])
    f = open(f'my_images{i}.jpeg', 'wb')
    f.write(IMAGE1.content)
    f.close()