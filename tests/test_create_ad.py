from locators import LoginPageLocators
from locators import AfterRegistrationLocators
from locators import AdLocators
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait


class TestCreateAd:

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

        driver.find_element(*AfterRegistrationLocators.BUTTON_EXIT).click()

        WebDriverWait(driver, 10).until(
            expected_conditions.visibility_of_element_located(
                LoginPageLocators.BUTTON_SIGN_IN_SIGN_UP
            )
        )

        return [save_email, save_password]

    def test_guest_cannot_create_listing(self, driver):

        driver.get("https://qa-desk.education-services.ru/")

        driver.find_element(*AdLocators.BUTTON_CREATE_AD).click()

        WebDriverWait(driver, 3).until(
            expected_conditions.visibility_of_element_located(
                (LoginPageLocators.BUTTON_ENTER)
            )
        )

        element = driver.find_element(*AdLocators.HEADER_IN_WINDOW_CREATE_AD)

        assert "Чтобы разместить объявление, авторизуйтесь" in element.text
        assert driver.find_element(*AdLocators.MODAL_WINDOW)

        driver.quit()


    def test_authorized_user_can_create_listing(self, email, password, driver):

        save_email, save_password = self._registration_user(email, password, driver)

        driver.find_element(*LoginPageLocators.BUTTON_SIGN_IN_SIGN_UP).click()

        WebDriverWait(driver, 3).until(
            expected_conditions.visibility_of_element_located(
                LoginPageLocators.BUTTON_NOT_ACCOUNT
            )
        )

        driver.find_element(*LoginPageLocators.INPUT_EMAIL).send_keys(save_email)
        driver.find_element(*LoginPageLocators.INPUT_PASSWORD).send_keys(save_password)

        driver.find_element(*LoginPageLocators.BUTTON_ENTER).click()

        WebDriverWait(driver, 10).until(
            expected_conditions.visibility_of_element_located(
                AfterRegistrationLocators.VISIBLE_USERNAME
            )
        )

        driver.find_element(*AdLocators.BUTTON_CREATE_AD).click()

        WebDriverWait(driver, 3).until(
            expected_conditions.visibility_of_element_located(
                AdLocators.HEADER_NEW_AD
            )
        )

        driver.find_element(*AdLocators.INPUT_NAME).send_keys('Мандарин')
        
        description = WebDriverWait(driver, 5).until(
    expected_conditions.element_to_be_clickable(
        AdLocators.SELECT_DESCRIPTION
    )
)
        description.send_keys("Многогнёздный")

        driver.find_element(*AdLocators.INPUT_PRICE).send_keys('250 ₽')

        buttons = WebDriverWait(driver, 10).until(
    expected_conditions.presence_of_all_elements_located(
        AdLocators.BUTTON_DROPDOWN
    )
)
        buttons[0].click() 
        driver.find_element(*AdLocators.SELECT_CATEGORY).click()
        buttons[1].click()
        driver.find_element(*AdLocators.SELECT_CITY).click()

        driver.find_element(*AdLocators.ITEM_CONDITION).click()
   
        driver.find_element(*AdLocators.BUTTON_PUBLISH).click()

        WebDriverWait(driver, 15).until(
    expected_conditions.invisibility_of_element_located(
        AdLocators.BUTTON_PUBLISH
    )
)

        element = WebDriverWait(driver, 5).until(
    expected_conditions.element_to_be_clickable(
        AfterRegistrationLocators.VISIBLE_PROFILE_PHOTO
    )
)

        driver.execute_script("arguments[0].scrollIntoView();", element) 
        element.click()

        WebDriverWait(driver, 15).until(expected_conditions.visibility_of_element_located(AdLocators.HEADER_PROFILE))

        ads_price = WebDriverWait(driver, 15).until(
    expected_conditions.visibility_of_element_located(
        AdLocators.ADS_PRICE
    )
)
        driver.execute_script("arguments[0].scrollIntoView();",ads_price)
        
        assert (driver.find_element(*AdLocators.ADS_NAME).text == 'Мандарин') and \
            (driver.find_element(*AdLocators.ADS_CITY).text == 'Нижний Новгород') and \
            (driver.find_element(*AdLocators.ADS_PRICE).text == '250 ₽')
                
        driver.quit()
