import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

verify = True
while verify == True:
    hold_time = input("Enter the hold time post test in seconds:")
    try:
        hold_time = float(hold_time);
        verify = False
    except:
        print("Wrong input, please try again.")

print(f"Selected {hold_time} seconds.")

CONTACT_URL = f"https://ecommerce-playground.lambdatest.io/index.php?route=information/contact"
BLOG_HOME_URL = f"https://ecommerce-playground.lambdatest.io/index.php?route=extension/maza/blog/home"

def start_driver():
    opts = webdriver.ChromeOptions()
    opts.add_argument("--window-size=1920,1080")
    return webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=opts)

def wait(drv, locator, t=10):
    return WebDriverWait(drv, t).until(EC.visibility_of_element_located(locator))

def t13_contact(drv):
    drv.get(CONTACT_URL)
    wait(drv, (By.ID, "input-name")).send_keys("UTS Tester")
    drv.find_element(By.ID, "input-email").send_keys("UTSTester@example.com")
    drv.find_element(By.ID, "input-enquiry").send_keys(
        "Automated test enquiry for assignment (Hello World! More Chars!)."
    )
    drv.find_element(By.CSS_SELECTOR, "input[type='submit'][value='Submit']").click()
    assert "contact" in (drv.title or "").lower() or drv.find_elements(By.CSS_SELECTOR, ".alert-success")
    time.sleep(float(hold_time))
    print("T13 Passed.")

def t14_open_latest_post(drv):
    drv.get(BLOG_HOME_URL)
    link = wait(drv, (By.CSS_SELECTOR,
        ".post-item h4 a, .article-thumb h4 a, .post-title a, .article a[href*='article']"
    ))
    href = link.get_attribute("href")
    link.click() if link.is_displayed() else drv.get(href)
    wait(drv, (By.CSS_SELECTOR, "h1, .post-title, .article-title"))
    time.sleep(float(hold_time))
    print("T14 Passed.")

def t15_visit_author(drv):
    author = None
    for sel in ("a[rel='author']", ".post-author a[href]", ".article-author a[href]", "a[href*='author']"):
        els = drv.find_elements(By.CSS_SELECTOR, sel)
        if els:
            author = els[0]; break
    assert author, "Author link not found on article."
    href = author.get_attribute("href")
    author.click() if author.is_displayed() else drv.get(href)
    wait(drv, (By.CSS_SELECTOR, "h1, h2, .author, .author-name, .author-profile"))
    assert "author" in (drv.current_url.lower() + " " + (drv.page_source.lower()))
    time.sleep(float(hold_time))
    print("T15 Passed.")

def main():
    drv = start_driver()
    try:
        t13_contact(drv)
        t14_open_latest_post(drv)
        t15_visit_author(drv)
        print("T13 -> T14 -> T15 completed.")
    finally:
        drv.quit()

if __name__ == "__main__":
    main()