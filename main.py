import random
from lxml import html
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
# import to_excel as se
# import pandas as pd
import os
# ************************************* Selenium Settings Start ************************************************************************

chrome_options = Options()
chrome_options.add_argument("--headless")
chrome_options.add_argument('--log-level=3')
chrome_options.add_argument("--window-size=1920x1080")
chrome_options.add_argument(
    "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36")

driver = webdriver.Chrome(options=chrome_options)  # Selenium webdriver to open the pages
# ************************************* Selenium Settings End ************************************************************************

urls = ["https://www.bog.gov.sa/ScientificContent/JudicialBlogs/AA1402-1426/Pages/default.aspx"]
# ,"http://www.bog.gov.sa/ScientificContent/JudicialBlogs/1402-1427/Pages/default.aspx","http://www.bog.gov.sa/ScientificContent/JudicialBlogs/1408-1423/Pages/default.aspx"]
for url in urls:
    driver.get(url)

    # page_source = driver.page_source
    # # print(page_source)
    # tree = html.fromstring(page_source)
    # print(tree)
    try:
        all_pdf_button = driver.find_element(By.XPATH, '//*[@title="المجموعة كاملة (PDF)"]')
        all_pdf_button.click()
        print("Clicked successfully")
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.XPATH, "//*[contains(@src, '.pdf')]"))
        )
        # page_source = driver.page_source
        # # print(page_source)
        # tree = html.fromstring(page_source)
        # all_pdf_links = tree.xpath("//*[contains(@src, '.pdf')]")
        # print("pdf Links on page 1 : ", all_pdf_links)

        all_pdf_links = driver.find_elements(By.XPATH, "//*[contains(@src, '.pdf')]")
        print("Total number of pdf Links on page 1 : ", len(all_pdf_links))

        for pdf_links in all_pdf_links:
            print("pdf Link :", pdf_links.get_attribute('src'))
    except Exception as e:
        print("Exception occured: ", e)

    time.sleep(1)


