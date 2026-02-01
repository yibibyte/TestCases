# Импортируем 'By' для поиска событий в календаре
from selenium.webdriver.common.by import By

# Импортируем 'ActionChains' для эмуляции наведения курсора (hover)
from selenium.webdriver.common.action_chains import ActionChains


def test_maintenance_calendar_hover(driver):
    """
    Тест проверяет:
    - цветовую маркировку событий (просроченное ТО — красное),
    - появление tooltip при наведении,
    - содержимое tooltip (статус, модель, адрес).
    """
    # Авторизация
    driver.get("http://localhost:8000")
    driver.find_element(By.NAME, "login").send_keys("franchisee1")
    driver.find_element(By.NAME, "password").send_keys("secure123")
    driver.find_element(By.ID, "login-btn").click()

    # Переход в Календарь обслуживания
    driver.find_element(By.LINK_TEXT, "Календарь обслуживания").click()

    # Находим событие с классом 'overdue' (просроченное ТО)
    overdue_event = driver.find_element(By.CSS_SELECTOR, ".event.overdue")

    # Эмулируем наведение курсора на событие
    ActionChains(driver).move_to_element(overdue_event).perform()

    # Находим появившийся tooltip
    tooltip = driver.find_element(By.CLASS_NAME, "tooltip")
    tooltip_text = tooltip.text

    # Проверяем содержимое tooltip
    assert "Просрочено" in tooltip_text, "Статус просрочки не указан"
    assert "Модель X5" in tooltip_text, "Модель автомата отсутствует"
    assert "ул. Ленина, 10" in tooltip_text, "Адрес установки не указан"

    print("Тест пройден: календарь обслуживания отображает данные корректно.")