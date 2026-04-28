from locators import LoginPageLocators
from locators import AfterRegistrationLocators
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait


class TestLogOut:

    def _registration_user(self, email, password, driver):

        save_email = email
        save_password = password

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
        driver.find_element(*LoginPageLocators.INPUT_EMAIL).send_keys(save_email)
        driver.find_element(*LoginPageLocators.INPUT_PASSWORD).send_keys(save_password)
        driver.find_element(*LoginPageLocators.INPUT_SUBMIT_PASSWORD).send_keys(
            save_password
        )

        driver.find_element(*LoginPageLocators.BUTTON_CREATE_ACCOUNT).click()

        WebDriverWait(driver, 10).until(
            expected_conditions.visibility_of_element_located(
                AfterRegistrationLocators.VISIBLE_USERNAME
            )
        )

    def test_logout(self, email, password, driver):

        self._registration_user(email, password, driver)

        driver.find_element(*AfterRegistrationLocators.BUTTON_EXIT).click()

        WebDriverWait(driver, 10).until(
            expected_conditions.visibility_of_element_located(
                LoginPageLocators.BUTTON_SIGN_IN_SIGN_UP
            )
        )

        assert driver.find_element(*LoginPageLocators.BUTTON_SIGN_IN_SIGN_UP)

        assert not driver.find_elements(*AfterRegistrationLocators.VISIBLE_USERNAME)

        driver.quit()
