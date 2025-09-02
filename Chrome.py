from selenium import webdriver
from selenium.webdriver.common.by import By

class Chrome:
    def driver(self):
        # Configuracoes do chrome para a automacao
        chromeOptions = webdriver.ChromeOptions()
        chromeOptions.add_argument("--headless") #Sem interface grafica
        chromeOptions.add_argument("--incognito") #Modo de navegação anônima
        driver = webdriver.Chrome(options=chromeOptions)

        return driver