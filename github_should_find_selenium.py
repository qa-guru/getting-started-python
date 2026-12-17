from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

def test_search():
    browser = webdriver.Chrome()
    browser.implicitly_wait(10)

    browser.get('https://github.com/search')
    browser.find_element(By.CSS_SELECTOR, '[aria-label="Search GitHub"]').send_keys('qa.guru', Keys.ENTER)
    assert 'QA.GURU' in browser.find_element(By.CSS_SELECTOR, '[data-testid="results-list"]').text

    browser.quit()