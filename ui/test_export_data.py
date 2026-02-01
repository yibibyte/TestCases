# Импортируем 'os' для проверки существования файла после экспорта
import os

# Импортируем 'time' для небольшой паузы (ждём завершения загрузки файла)
import time

# Импортируем 'By' для поиска кнопки экспорта
import os
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_export_automats_data(driver):
    """
    Тест проверяет экспорт данных из раздела 'Торговые автоматы' в формат CSV.
    Файл должен сохраниться в папку 'test_downloads'.
    """
    # Создаём папку для загрузок
    download_dir = os.path.abspath("test_downloads")
    os.makedirs(download_dir, exist_ok=True)

    # Авторизация
    driver.get("http://localhost:8000")
    driver.find_element(By.NAME, "login").send_keys("franchisee1")
    driver.find_element(By.NAME, "password").send_keys("secure123")
    driver.find_element(By.ID, "login-btn").click()

    # Навигация в раздел Администрирования
    driver.find_element(By.LINK_TEXT, "Администрирование").click()

    # Ждём появления подменю
    wait = WebDriverWait(driver, 10)
    wait.until(EC.presence_of_element_located((By.LINK_TEXT, "Торговые автоматы")))

    # Переход в подраздел
    driver.find_element(By.LINK_TEXT, "Торговые автоматы").click()

    # Экспорт
    driver.find_element(By.ID, "export-csv").click()
    time.sleep(2)  # Ждём завершения загрузки

    # Проверка
    download_path = os.path.abspath("test_downloads/automats.csv")
    assert os.path.exists(download_path), f"Файл не найден: {download_path}"

    # Очистка (опционально)
    os.remove(download_path)