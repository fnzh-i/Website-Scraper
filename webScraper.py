# WEBSITE SCRAPER Created: May 2023

import requests
from bs4 import BeautifulSoup

# Scrapes the first website for desktops
baseurl1 = " " ## e.g. "https://www.alibaba.com/"

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.36 Edge/16.16299'
}

productLinks = []

for x in range(1, 7):
    req = requests.get(f"https://www.alibaba.com/trade/search?spm=a2700.galleryofferlist.0.0.44d34760TEdBo6&fsb=y&IndexArea=product_en&keywords=Desktops&productId=1600565180270&viewtype=L&&page={x}")
    soup = BeautifulSoup(req.content, 'html.parser')

    productList = soup.find_all('div', class_="list-no-v2-outter J-offer-wrapper traffic-product-card")

    for item in productList:
        for link in item.find_all('a', href=True):
            if "product-detail" in link['href']:
                productLinks.append("https:" + link['href'])

# Scrapes the second website for desktops
baseurl2 =  " " ## e.g. "https://pcx.com.ph/"

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.36 Edge/16.16299'
}

for x in range(2, 7):
    req = requests.get(f"https://pcx.com.ph/product-category/pc-packages/?per_page={x}")
    soup = BeautifulSoup(req.content, 'html.parser')

    productList = soup.find_all('h3', class_="product-title")

    for item in productList:
        for link in item.find_all('a', href=True):
            if "shop" in link['href']:
                productLinks.append(link['href'])

# Scrapes the second website for laptops 
baseurl3 =  " " ## e.g. "https://pcx.com.ph/"

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.36 Edge/16.16299'
}

for x in range(2, 15):
    req = requests.get(f"https://pcx.com.ph/product-category/laptops/page/{x}/")
    soup = BeautifulSoup(req.content, 'lxml')

    productList = soup.find_all('h3', class_="product-title")

    for item in productList:
        for link in item.find_all('a', href=True):
            if "shop" in link['href']:
                productLinks.append(link['href'])

# print(f'This is product links: {productLinks}\n')


uniqueLinks = []
for link in productLinks:
    if link not in uniqueLinks:
        uniqueLinks.append(link)

# print(f'This is Unique links:  {uniqueLinks}')

#testlink = 'https://www.alibaba.com/https://sale.alibaba.com/page/dhvcxfps0'

for i, link in enumerate(uniqueLinks):
    try:
        req = requests.get(link, headers=headers)
        soup = BeautifulSoup(req.content, 'lxml')

        name = soup.select_one("div.product-title, h1.product_title.entry-title")
        if name:  # Check if the element exists before accessing its text
            name = name.text.strip()
        else:
            name = "Unavailable to fetch Name of product"

        quantity = soup.select_one("div.quality, span.mop")
        if quantity:
            quantity = quantity.text.strip()
        else:
            quantity = "Unavailable to fetch Quantity"

        price = soup.select_one("span.promotion, span.price, span.woocommerce-Price-amount amount")
        if price:
            price = price.text.strip()
        else:
            price = "Unavailable to fetch prices"


        # desktopLinks = link

        # Desktops = {
        #             'name': name,
        #             'quantity': quantity,
        #             'price': price,
        #          }


        
        print ('---------------------------------------------------------------------------------------------------------------------------\n')
        print (f'                                                         PRODUCT {i + 1}\n\n')
        print (f"Product: {name} \nQuantity: {quantity} \nPrice: {price} \nLink: {link}\n")
        print ('----------------------------------------------------------------------------------------------------------------------------\n\n')
    except Exception as e:
        print(f"Error: {e}")
        continue

