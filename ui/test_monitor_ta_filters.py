# Импортируем 'By' для поиска элементов на странице
from selenium.webdriver.common.by import By

# Импортируем 'WebDriverWait' для явного ожидания появления элементов (вместо time.sleep)
from selenium.webdriver.support.ui import WebDriverWait

# Импортируем 'expected_conditions' (сокращённо EC) — набор условий для ожидания
from selenium.webdriver.support import expected_conditions as EC


def test_monitor_ta_filters(driver):
    """
    Тест проверяет работу фильтрации в разделе 'Монитор ТА':
    - выбор статуса 'работает' (зелёный),
    - обновление таблицы,
    - корректность отображения только зелёных автоматов.
    """
    # Авторизация (повторяется для независимости теста)
    driver.get("http://localhost:8000")
    driver.find_element(By.NAME, "login").send_keys("franchisee1")
    driver.find_element(By.NAME, "password").send_keys("secure123")
    driver.find_element(By.ID, "login-btn").click()

    # Переход в нужный раздел через ссылку
    driver.find_element(By.LINK_TEXT, "Монитор ТА").click()

    # Выбор фильтра по ID чекбокса (зелёный статус)
    driver.find_element(By.ID, "status-green").click()

    # Применение фильтров
    driver.find_element(By.ID, "apply-filters").click()

    # Ждём, пока таблица обновится (до 10 секунд)
    wait = WebDriverWait(driver, 10)
    wait.until(EC.presence_of_element_located((By.ID, "ta-table")))

    # Получаем все строки таблицы
    rows = driver.find_elements(By.CSS_SELECTOR, "#ta-table tbody tr")
    assert len(rows) > 0, "Таблица пуста после фильтрации"

    # Проверяем, что у каждой строки статус — зелёный
    for row in rows:
        status_badge = row.find_element(By.CLASS_NAME, "status-badge")
        assert "green" in status_badge.get_attribute("class"), "Найден не зелёный автомат"

    # Проверяем, что поле 'Итого автоматов' обновилось
    total_text = driver.find_element(By.ID, "total-automats").text
    assert "Итого автоматов:" in total_text, "Поле 'Итого автоматов' не содержит ожидаемого текста"

    print("Тест пройден: фильтрация в Монитор ТА работает корректно.")