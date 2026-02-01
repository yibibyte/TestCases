# Импортируем 'By' — перечисление стратегий поиска элементов (ID, NAME, CSS_SELECTOR и др.)
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_login_and_dashboard_display(driver):
    """
    Тест проверяет:
    - успешную авторизацию,
    - отображение данных сотрудника (ФИО, роль, фото),
    - наличие всех 5 KPI-блоков на главной странице.
    """
    # Открываем локальное веб-приложение (замените URL при развёртывании на площадке)
    driver.get("http://localhost:8000")
    # driver.get("https://example.com")
    # Ждём, пока поле логина появится (до 10 секунд)
    login_field = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.NAME, "login"))
    )
    # login_field.send_keys("franchisee1")
    # driver.find_element(By.NAME, "password").send_keys("secure123")
    # driver.find_element(By.ID, "login-btn").click()

    # Находим поля ввода по атрибуту 'name' и вводим учётные данные
    driver.find_element(By.NAME, "login").send_keys("franchisee1")
    driver.find_element(By.NAME, "password").send_keys("secure123")

    # Нажимаем кнопку входа по уникальному ID
    driver.find_element(By.ID, "login-btn").click()

    # Проверяем, что ФИО и роль отображаются на странице (простая проверка текста)
    assert "Иванов И.И." in driver.page_source, "ФИО не найдено на странице"
    assert "Франчайзи" in driver.page_source, "Роль не отображается"

    # Проверяем наличие аватара пользователя по ID
    assert driver.find_element(By.ID, "user-photo"), "Фото пользователя отсутствует"

    # Список обязательных блоков, которые должны быть на Dashboard согласно ТЗ
    required_blocks = [
        "efficiency-block",
        "network-status-block",
        "summary-block",
        "sales-dynamics-block",
        "news-block"
    ]

    # Проверяем, что каждый блок существует на странице (по ID)
    for block_id in required_blocks:
        assert driver.find_element(By.ID, block_id), f"Блок {block_id} не найден"

    print("Тест пройден: авторизация и Dashboard отображаются корректно.")