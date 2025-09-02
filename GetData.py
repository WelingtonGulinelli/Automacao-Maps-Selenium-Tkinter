from Chrome import Chrome
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class GetData:
    def get(self, from_city, to_city):
        driver = Chrome().driver()
        driver.get("https://www.google.com/maps/dir/" + from_city + "/" + to_city)

        try:
            wait = WebDriverWait(driver, 20)
            result = wait.until(
                EC.presence_of_element_located((By.XPATH, '//*[@id="section-directions-trip-0"]/div[1]/div/div[1]/div[2]/div'))
            )
            text = result.text
        except Exception as e:
            text = f"Erro ao buscar distância: {e}"

        driver.save_screenshot(from_city + "-" + to_city + ".png") #salvar print da tela

        return text

