# Импортируем модуль 'os' для работы с файловой системой (создание папок, пути)
import os

# Импортируем декоратор '@pytest.fixture' для создания фикстур — переиспользуемых компонентов тестов
import pytest

# Импортируем основной класс 'webdriver' из Selenium для управления браузером
from selenium import webdriver

# Импортируем класс 'Service' для корректной передачи пути к драйверу (требуется в Selenium 4+)
from selenium.webdriver.chrome.service import Service

# Импортируем 'Options' для настройки поведения браузера Chrome (например, папка загрузок)
from selenium.webdriver.chrome.options import Options

# Импортируем 'ChromeDriverManager' для автоматической загрузки подходящей версии chromedriver
from webdriver_manager.chrome import ChromeDriverManager


@pytest.fixture(scope="function")
def driver():
    """
    Фикстура 'driver' создаёт экземпляр браузера Chrome перед каждым тестом
    и закрывает его после завершения. Это обеспечивает изоляцию тестов.
    """
    # Создаём папку 'test_downloads' в корне проекта для хранения экспортированных файлов
    download_dir = os.path.abspath("test_downloads")
    os.makedirs(download_dir, exist_ok=True)  # Создаёт папку, если её нет

    # Настраиваем опции Chrome: отключаем всплывающие окна при загрузке
    chrome_options = Options()
    prefs = {
        "download.default_directory": download_dir,  # Куда сохранять файлы
        "download.prompt_for_download": False,  # Не спрашивать подтверждение
        "download.directory_upgrade": True,  # Разрешить замену директории
        "safebrowsing.enabled": True  # Безопасный просмотр
    }
    chrome_options.add_experimental_option("prefs", prefs)

    # Добавляем аргументы для стабильной работы в CI/CD и на разных ОС
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")

    # Автоматически устанавливаем и подключаем актуальный ChromeDriver
    service = Service(ChromeDriverManager().install())

    # Запускаем браузер с заданными настройками
    driver = webdriver.Chrome(service=service, options=chrome_options)
    driver.maximize_window()  # Максимизируем окно для лучшей видимости элементов

    yield driver  # Передаём управление тесту

    # После завершения теста — закрываем браузер (гарантирует очистку ресурсов)
    driver.quit()
