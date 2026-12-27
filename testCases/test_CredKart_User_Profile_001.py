import pytest
from faker import Faker
from setuptools import depends

from pageObjects.Login_Page import Login_Page_Class # user define class import
from pageObjects.Registration_Page import Registration_Page_Class
from Utilities.Read_Config import ReadConfigClass
from Utilities.Logger import log_generator_class
import allure


@pytest.mark.usefixtures("browser_setup") # new
class Test001:
    driver = None # new
    email = ReadConfigClass.get_data_for_email()
    password = ReadConfigClass.get_data_for_password()
    home_page_url = ReadConfigClass.get_home_page_url()
    registration_url = ReadConfigClass.get_registration_urls()
    login_url = ReadConfigClass.get_login_url()
    log = log_generator_class.loggen_method()


    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("verify application url")
    @allure.description("This test case is to validate credkart title functionality ")
    @allure.link(home_page_url)
    @allure.story("Story 1")
    @allure.epic("Epic 1")
    @pytest.mark.smoke
    @pytest.mark.regression
    @pytest.mark.flaky(reruns=1 , reruns_delay = 1)
   # @pytest.mark.dependency(name = "test_Credkart_URL_001")
    def test_Credkart_URL_001(self):
        self.log.info("TestCase test_CredKart_URL_001 is started")
        self.driver.get(self.home_page_url)
        self.log.info(f"Opening Browser landing on:{self.home_page_url}")
        self.log.info("Checking page title")
        if self.driver.title == "CredKart":
            self.log.info(f"page title is correct and landed on correct url --> {self.home_page_url}")
            self.log.info("Taking screenshots")
            self.driver.save_screenshot(".\\Screenshots\\CredKart_Home_Page_pass.png")
            allure.attach.file(".\\Screenshots\\CredKart_Home_Page_pass.png" , name = "CredKart_Home_Page_pass" ,
                               attachment_type=allure.attachment_type.PNG)
            self.log.info("TestCase test_Credkart_URL_001 is pass")
        else :
            self.log.info(f"page title is incorrect and landed on this url --> {self.home_page_url}")
            self.log.info("Taking screenshots")
            self.driver.save_screenshot(".\\Screenshots\\CredKart_Home_Page_fail.png")
            allure.attach.file(".\\Screenshots\\CredKart_Home_Page_fail.png" , name = "CredKart_Home_Page_fail" ,
                               attachment_type=allure.attachment_type.PNG)

            self.log.info("TestCase test_Credkart_URL_001 is failed")

            assert False
        self.log.info("TestCase test_Credkart_URL_001 is completed")


    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("verify User login ")
    @allure.description("This test case is to validate credkart user login functionality ")
    @allure.link(login_url)
    @allure.story("Story 2")
    @allure.epic("Epic 1")
    @pytest.mark.smoke
    @pytest.mark.regression
    @pytest.mark.user_profile
    @pytest.mark.flaky(reruns=1 , reruns_delay = 1)
  #  @pytest.mark.dependency(depends = ["test_Credkart_URL_001"])
    def test_Credkart_login_002(self):
        self.log.info("TestCase test_Credkart_login_002 is started")
        self.driver.get(self.login_url)
        self.log.info(f"Opening Browser landing on:{self.test_Credkart_login_002}")
        self.lp = Login_Page_Class(self.driver) # Object

        # Enter Email

        # email = self.driver.find_element(By.ID, "email")
        # email.send_keys("CredenceTest_5005@credence.in")
        self.log.info(f"Entering email:{self.email}")
        self.lp.enter_email(self.email)

        # Enter Password

        # password = self.driver.find_element(By.ID, "password")
        # password.send_keys("Password@123")
        self.log.info(f"Entering password")
        self.lp.enter_password(self.password)

        # Click on login button
        # login_button = self.driver.find_element(By.CLASS_NAME, "btn-primary")
        # login_button.click()
        self.log.info("Clinking on login button")
        self.lp.click_submit()


        self.log.info("Checking login status")
        if self.lp.verify_menu()== "Pass":
            self.log.info("Login pass")
            self.log.info("Click on menu button")
            self.lp.click_menu()
            self.log.info("Click on logout button")
            self.lp.click_logout()
            self.log.info("Taking screenshot for login pass")
            self.driver.save_screenshot(".\\Screenshots\\User_Login_pass.png")
            allure.attach.file(".\\Screenshots\\User_Login_pass.png" , name = "User_Login_pass" ,
                               attachment_type=allure.attachment_type.PNG)

            self.log.info("TestCase test_Credkart_login_002 is pass")
        else:
            self.log.info("Login fail")
            self.log.info("Taking screenshot for login fail")
            self.driver.save_screenshot(".\\Screenshots\\User_Login_fail.png")
            allure.attach.file(".\\Screenshots\\User_Login_fail.png", name="User_Login_fail",
                               attachment_type=allure.attachment_type.PNG)
            self.log.info("TestCase test_Credkart_login_002 is fail")

            assert False
        self.log.info("TestCase test_Credkart_login_002 is completed")

    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("verify user registration ")
    @allure.description("This test case is to validate credkart title functionality ")
    @allure.link(registration_url)
    @allure.story("Story 3")
    @allure.epic("Epic 1")
    @pytest.mark.smoke
    @pytest.mark.regression
    @pytest.mark.user_profile
    @pytest.mark.flaky(reruns=1 , reruns_delay = 1)
   # @pytest.mark.dependency(depends = ["test_Credkart_URL_001"])
    def test_Credkart_Registration_003(self):
        self.log.info("TestCase test_Credkart_Registration_003 is started")
        self.driver.get(self.registration_url)
        self.log.info(f"Opening Browser landing on:{self.test_Credkart_Registration_003}")

        name_data = Faker().name()

        print(f"name_data-->{name_data}")

        email_data = Faker().email()

        print(f"email_data-->{email_data}")

        self.rp = Registration_Page_Class(self.driver)
        self.lp = Login_Page_Class(self.driver)

        # Enter Name
        #self.driver.find_element(By.ID, "name").send_keys(name_data)
        self.log.info(f"Enetring name:{name_data}")
        self.rp.enter_name(name_data)

        # Enter Email
       #self.driver.find_element(By.ID, "email").send_keys(email_data)
        self.log.info(f"Entering Email:{email_data}")
        self.lp.enter_email(email_data)

        # Enter Password
        #self.driver.find_element(By.ID, "password").send_keys("Password@123")
        self.log.info(f"Entering password")
        self.lp.enter_password(self.password)

        # Enter Confirm Password
        # self.driver.find_element(By.ID, "password-confirm").send_keys("Password@123")
        self.log.info(f"Entering confirm password")
        self.rp.enter_confirm_password("Password@123")

        # Click Register Button
        #self.driver.find_element(By.CLASS_NAME, "btn-primary").click()
        self.log.info("click on register button")
        self.lp.click_submit()




        self.log.info("Checking registration status")
        if self.lp.verify_menu() == "Pass":
            self.log.info("registration pass")
            self.log.info("Click on menu button")
            self.lp.click_menu()
            self.log.info("Click on logout button")
            self.lp.click_logout()
            self.log.info("Taking screenshot for registration pass")
            self.driver.save_screenshot(".\\Screenshots\\User_registration_pass.png")
            allure.attach.file(".\\Screenshots\\User_registration_pass.png", name="User_registration_pass",
                               attachment_type=allure.attachment_type.PNG)
            self.log.info("TestCase test_Credkart_Registration_003 is pass")
        else:
            self.log.info("registration fail")
            self.log.info("Taking screenshot for registration fail")
            self.driver.save_screenshot(".\\Screenshots\\User_registration_fail.png")
            allure.attach.file(".\\Screenshots\\User_registration_fail.png", name="User_registration_fail",
                               attachment_type=allure.attachment_type.PNG)
            self.log.info("TestCase test_Credkart_Registration_003 is fail")

            assert False
        self.log.info("TestCase test_Credkart_Registration_003 is completed")

# pytest -v -s -n auto --html=HTMLReports/my_report.html --browser chrome
#pytest -v -s -n auto --html=HTMLReports/myreports.html --alluredir="AllureReports"
#allure serve "AllureReports"