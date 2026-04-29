from locators import LoginPageLocators
from locators import AfterRegistrationLocators
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from constants import BASE_URL, PASSWORD


class TestLogIn:

    def _registration_user(self, email, driver):

        save_email = email

        driver.get(BASE_URL)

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
        driver.find_element(*LoginPageLocators.INPUT_PASSWORD).send_keys(PASSWORD)
        driver.find_element(*LoginPageLocators.INPUT_SUBMIT_PASSWORD).send_keys(
            PASSWORD
        )

        driver.find_element(*LoginPageLocators.BUTTON_CREATE_ACCOUNT).click()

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

        return save_email

    def test_login(self, email, driver):

        save_email = self._registration_user(email, driver)

        driver.find_element(*LoginPageLocators.BUTTON_SIGN_IN_SIGN_UP).click()

        WebDriverWait(driver, 3).until(
            expected_conditions.visibility_of_element_located(
                LoginPageLocators.BUTTON_NOT_ACCOUNT
            )
        )

        driver.find_element(*LoginPageLocators.INPUT_EMAIL).send_keys(save_email)
        driver.find_element(*LoginPageLocators.INPUT_PASSWORD).send_keys(PASSWORD)

        driver.find_element(*LoginPageLocators.BUTTON_ENTER).click()

        WebDriverWait(driver, 10).until(
            expected_conditions.visibility_of_element_located(
                AfterRegistrationLocators.VISIBLE_USERNAME
            )
        )

        element = driver.find_element(*AfterRegistrationLocators.VISIBLE_USERNAME)

        assert element.text == "User."
        assert driver.find_element(*AfterRegistrationLocators.VISIBLE_PROFILE_PHOTO)

