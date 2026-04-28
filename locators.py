from selenium.webdriver.common.by import By


class LoginPageLocators:
    BUTTON_SIGN_IN_SIGN_UP = (By.XPATH, ".//button[text() = 'Вход и регистрация']")
    BUTTON_NOT_ACCOUNT = (By.XPATH, ".//button[text() = 'Нет аккаунта']")
    BUTTON_CREATE_ACCOUNT = (By.XPATH, ".//button[text() = 'Создать аккаунт']")
    INPUT_EMAIL = (By.NAME, "email")
    INPUT_PASSWORD = (By.NAME, "password")
    INPUT_SUBMIT_PASSWORD = (By.NAME, "submitPassword")
    ERROR_TEXT = (By.CLASS_NAME, "input_span__yWPqB")
    RED_FRAME_INPUT_EMAIL = (
        By.XPATH,
        ".//input[@placeholder = 'Введите Email']/parent::div",
    )
    RED_FRAME_INPUT_PASSWORD = (
        By.XPATH,
        ".//input[@placeholder = 'Пароль']/parent::div",
    )
    RED_FRAME_SUBMIT_PASSWORD = (
        By.XPATH,
        ".//input[@placeholder = 'Повторите пароль']/parent::div",
    )
    BUTTON_ENTER = (By.XPATH, ".//button[text() = 'Войти']")


class AfterRegistrationLocators:
    VISIBLE_USERNAME = (By.XPATH, ".//div[@class = 'columnSmall']/h3")
    VISIBLE_PROFILE_PHOTO = (By.CLASS_NAME, "circleSmall")
    BUTTON_EXIT = (By.CSS_SELECTOR, ".btnSmall")


class AdLocators:
    BUTTON_CREATE_AD =  (By.XPATH, ".//button[text() = 'Разместить объявление']")
    HEADER_IN_WINDOW_CREATE_AD = (By.XPATH, ".//div[@class = 'popUp_titleRow__M7tGg']/h1[@class = 'h1']")
    MODAL_WINDOW = (By.CSS_SELECTOR, ".homePage_modal__zSdUB")
    HEADER_NEW_AD = (By.XPATH, ".//h1[text()='Новое объявление']")
    INPUT_NAME = (By.NAME,"name")
    INPUT_PRICE = (By.NAME,"price")
    BUTTON_DROPDOWN = (By.CSS_SELECTOR, ".dropDownMenu_input__itKtw button")
    SELECT_CATEGORY = (By.XPATH, ".//div[contains(@class,'dropDownMenu_options')]//span[text()='Садоводство']")
    SELECT_CITY = (By.XPATH, ".//div[contains(@class,'dropDownMenu_options')]//span[text()='Нижний Новгород']")
    SELECT_DESCRIPTION = (By.XPATH, "//textarea[@name='description']")
    ITEM_CONDITION = (By.XPATH, ".//label[text() = 'Б/У']/parent::div/div")
    BUTTON_PUBLISH = (By.XPATH, ".//button[text() = 'Опубликовать']")
    HEADER_PROFILE = (By.XPATH, ".//h1[text() = 'Мой профиль']")
    ADS_PRICE = (By.XPATH, ".//div[@class = 'price']/h2")
    ADS_NAME = (By.XPATH, ".//div[@class = 'about']/h2")
    ADS_CITY = (By.XPATH, ".//div[@class = 'about']/h3")
