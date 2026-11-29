def test_navigation():
    driver = webdriver.Chrome()
    base_url = "https://httpbin.qa-territory.online"
    driver.get(base_url)
    driver.find_element(By.LINK_TEXT, "HTML Form").click()
    assert "/forms/post" in driver.current_url
    driver.back()
    assert driver.current_url == base_url
    driver.quit()