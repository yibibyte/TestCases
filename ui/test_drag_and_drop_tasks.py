# Импортируем 'ActionChains' — класс для эмуляции сложных действий (drag-and-drop, hover и др.)
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_drag_and_drop_task_assignment(driver):
    """
    Тест проверяет возможность переноса задачи между сотрудниками
    с помощью drag-and-drop в разделе 'График работ'.
    """
    driver.get("http://localhost:8000")
    driver.find_element(By.NAME, "login").send_keys("franchisee1")
    driver.find_element(By.NAME, "password").send_keys("secure123")
    driver.find_element(By.ID, "login-btn").click()

    driver.find_element(By.LINK_TEXT, "График работ").click()

    task = driver.find_element(By.ID, "task-123")
    employee_slot = driver.find_element(By.ID, "employee-456-slot")

    actions = ActionChains(driver)
    actions.drag_and_drop(task, employee_slot).perform()

    # Проверка: задача в новом слоте
    new_slot = driver.find_element(By.ID, "employee-456-slot")
    assert "Задача №123" in new_slot.text

    # 🔑 КЛЮЧЕВОЕ ИЗМЕНЕНИЕ: ждём появления текста
    wait = WebDriverWait(driver, 10)
    wait.until(
        EC.text_to_be_present_in_element((By.ID, "save-status"), "Изменения сохранены")
    )

    print("Тест пройден: drag-and-drop и сохранение работают корректно.")