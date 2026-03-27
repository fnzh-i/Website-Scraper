# Website Scraper

A Python-based web scraping tool designed to aggregate product information (Desktops and Laptops) from multiple e-commerce platforms like Alibaba and PC Express.

## https://github.com/fnzh-i/website-scraper

## 🧩 Project Status

> 🚧 **This project was developed back in 2023 as a technical requirement for a professor. It serves as a practical demonstration of web crawling, HTML parsing, and data cleaning using Python.** The scraper is functional for specific target URLs, but selector maintenance and anti-scraping bypasses are being refined for better reliability.

-----

## 🗺️ Roadmap

  - [x] **Core Scraper Logic**

      - [x] Implement multi-page crawling for Alibaba and PC Express
      - [x] Integrate `BeautifulSoup` for HTML parsing and data extraction
      - [x] Handle User-Agent headers to mimic browser behavior
      - [x] Develop duplicate link filtering for unique product sets

  - [ ] **Data Refinement & Export**

      - [x] Extract Product Name, Quantity, and Pricing dynamically

      ### Future Updates
      - [ ] Implement data export to CSV or JSON formats
      - [ ] Add support for more hardware categories (e.g., PC Components)
      - [ ] Optimize request speeds using `aiohttp` or `threading`

-----

### 🛠️ Technologies Used

  * **Python**: Core programming language.
  * **Requests**: For handling HTTP protocols.
  * **BeautifulSoup4**: For parsing HTML and LXML documents.

-----

### 👨‍💻 Author

Author: **@fnzh-i**

Role: Web & Software Developers

📅 Created: May 2023
💬 "Romanticize the process — make the grind exciting, not exhausting"