from locators import LoginPageLocators
from locators import AfterRegistrationLocators
import random
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait


class TestUserRegistration:

    def _registration_user(self, email, password, driver):

        driver.get("https://qa-desk.education-services.ru/")

        driver.find_element(*LoginPageLocators.BUTTON_SIGN_IN_SIGN_UP).click()

        WebDriverWait(driver, 3).until(
            expected_conditions.visibility_of_element_located(
                LoginPageLocators.BUTTON_NOT_ACCOUNT
            )
        )

        driver.find_element(*LoginPageLocators.BUTTON_NOT_ACCOUNT).click()

        WebDriverWait(driver, 3).until(
            expected_conditions.visibility_of_element_located(
                LoginPageLocators.BUTTON_CREATE_ACCOUNT
            )
        )
        driver.find_element(*LoginPageLocators.INPUT_EMAIL).send_keys(email)
        driver.find_element(*LoginPageLocators.INPUT_PASSWORD).send_keys(password)
        driver.find_element(*LoginPageLocators.INPUT_SUBMIT_PASSWORD).send_keys(
            password
        )

        driver.find_element(*LoginPageLocators.BUTTON_CREATE_ACCOUNT).click()

    def test_user_registration(self, email, password, driver):

        self._registration_user(email, password, driver)

        WebDriverWait(driver, 10).until(
            expected_conditions.visibility_of_element_located(
                AfterRegistrationLocators.VISIBLE_USERNAME
            )
        )

        element = driver.find_element(*AfterRegistrationLocators.VISIBLE_USERNAME)

        assert element.text == "User."
        assert driver.find_element(*AfterRegistrationLocators.VISIBLE_PROFILE_PHOTO)

        driver.quit()

    def test_registration_with_invalid_email_format_should_show_error(self, driver):

        driver.get("https://qa-desk.education-services.ru/")

        driver.find_element(*LoginPageLocators.BUTTON_SIGN_IN_SIGN_UP).click()

        WebDriverWait(driver, 3).until(
            expected_conditions.visibility_of_element_located(
                LoginPageLocators.BUTTON_NOT_ACCOUNT
            )
        )

        driver.find_element(*LoginPageLocators.BUTTON_NOT_ACCOUNT).click()

        WebDriverWait(driver, 3).until(
            expected_conditions.visibility_of_element_located(
                LoginPageLocators.BUTTON_CREATE_ACCOUNT
            )
        )

        driver.find_element(*LoginPageLocators.INPUT_EMAIL).send_keys(
            random.randint(1, 90)
        )

        driver.find_element(*LoginPageLocators.BUTTON_CREATE_ACCOUNT).click()

        WebDriverWait(driver, 5).until(
            expected_conditions.presence_of_element_located(
                LoginPageLocators.ERROR_TEXT
            )
        )

        assert (
            driver.find_element(*LoginPageLocators.RED_FRAME_INPUT_EMAIL).get_attribute(
                "class"
            )
            == "input_inputError__fLUP9"
        )

        assert (
            driver.find_element(
                *LoginPageLocators.RED_FRAME_INPUT_PASSWORD
            ).get_attribute("class")
            == "input_inputError__fLUP9"
        )

        assert (
            driver.find_element(
                *LoginPageLocators.RED_FRAME_SUBMIT_PASSWORD
            ).get_attribute("class")
            == "input_inputError__fLUP9"
        )

        assert driver.find_element(*LoginPageLocators.ERROR_TEXT).text == "Ошибка"

        driver.quit()

    def test_registration_of_an_existing_user(self, email, password, driver):

        save_email = email
        save_password = password
        self._registration_user(save_email, save_password, driver)

        WebDriverWait(driver, 10).until(
            expected_conditions.visibility_of_element_located(
                AfterRegistrationLocators.VISIBLE_USERNAME
            )
        )

        driver.find_element(*AfterRegistrationLocators.BUTTON_EXIT).click()

        WebDriverWait(driver, 10).until(
            expected_conditions.visibility_of_element_located(
                LoginPageLocators.BUTTON_SIGN_IN_SIGN_UP
            )
        )

        self._registration_user(save_email, save_password, driver)

        WebDriverWait(driver, 10).until(
            expected_conditions.visibility_of_element_located(
                LoginPageLocators.ERROR_TEXT
            )
        )

        assert (
            driver.find_element(*LoginPageLocators.RED_FRAME_INPUT_EMAIL).get_attribute(
                "class"
            )
            == "input_inputError__fLUP9"
        )

        assert (
            driver.find_element(
                *LoginPageLocators.RED_FRAME_INPUT_PASSWORD
            ).get_attribute("class")
            == "input_inputError__fLUP9"
        )

        assert (
            driver.find_element(
                *LoginPageLocators.RED_FRAME_SUBMIT_PASSWORD
            ).get_attribute("class")
            == "input_inputError__fLUP9"
        )

        assert driver.find_element(*LoginPageLocators.ERROR_TEXT).text == "Ошибка"

        driver.quit()
