import allure
import pytest
from coverage.files import actual_path
from faker import Faker

from Utilities import Excel_Utils
from pageObjects.Login_Page import Login_Page_Class # user define class import
from pageObjects.Registration_Page import Registration_Page_Class
from Utilities.Read_Config import ReadConfigClass
from Utilities.Logger import log_generator_class

@pytest.mark.usefixtures("browser_setup") # new
class Test001:
    driver = None # new
    home_page_url = ReadConfigClass.get_home_page_url()
    registration_url = ReadConfigClass.get_registration_urls()
    login_url = ReadConfigClass.get_login_url()
    log = log_generator_class.loggen_method()

    @allure.severity(allure.severity_level.BLOCKER)
    @allure.title("verify use login with data driven testing")
    @allure.description("This test case is to validate credkart user login with DDT functionality ")
    @allure.link(home_page_url)
    @allure.story("Story 4")
    @allure.epic("Epic 1")
    @pytest.mark.regression
    @pytest.mark.user_profile
   # @pytest.mark.dependency(depends = ["test_Credkart_URL_001"])
    def test_Credkart_login_params_004(self,credkart_login_data):
        self.log.info("TestCase test_Credkart_login_params_004 is started")
        self.driver.get(self.login_url)
        self.log.info(f"Opening Browser landing on:{self.test_Credkart_login_params_004}")
        self.lp = Login_Page_Class(self.driver) # Object
        self.email = credkart_login_data[0]
        self.password = credkart_login_data[1]
        self.expected_result = credkart_login_data[2]


        self.log.info(f"Entering email:{self.email}")
        self.lp.enter_email(self.email)


        self.log.info(f"Entering password")
        self.lp.enter_password(self.password)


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
            self.driver.save_screenshot(f".\\Screenshots\\User_Login_pass{self.email}.png")
            self.log.info("TestCase test_Credkart_login_params_004 is pass")
            actual_result = 'login_pass'
        else:
            self.log.info("Login fail")
            self.log.info("Taking screenshot for login fail")
            self.driver.save_screenshot(f".\\Screenshots\\User_Login_fail{self.email}.png")
            self.log.info("TestCase test_Credkart_login_params_004 is fail")

            actual_result = 'login_fail'
        assert actual_result == self.expected_result , f"{actual_result} != {self.expected_result}"
        self.log.info("TestCase test_Credkart_login_params_004 is completed")



    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("verify use login with DDT excel")
    @allure.description("This test case is to validate credkart user login with DDT excel")
    @allure.link(home_page_url)
    @allure.story("Story 5")
    @allure.epic("Epic 1")
    @pytest.mark.regression
    @pytest.mark.user_profile
  #  @pytest.mark.dependency(depends = ["test_Credkart_URL_001"])
    def test_Credkart_login_excel_005(self):
        excel_path = ".\\TestData\\Test_Data .xlsx"
        sheet_name = "Login_Data"

        self.log.info("TestCase test_Credkart_login_excel_005 is started")
        self.driver.get(self.login_url)
        self.log.info(f"Opening Browser landing on:{self.test_Credkart_login_excel_005}")
        self.lp = Login_Page_Class(self.driver)  # Object

        # now find and store max row
        self.rows = Excel_Utils.get_row_count(excel_path, sheet_name)
        print(f"number of rows in xl sheet:- {self.rows}")

        result_list = []

        for i in range(2,self.rows+1):
            self.driver.get(self.login_url)
            self.log.info(f"Opening Browser landing on:{self.test_Credkart_login_excel_005}")
            self.email = Excel_Utils.read_data(excel_path, sheet_name,i,2)
            self.password = Excel_Utils.read_data(excel_path, sheet_name, i, 3)
            self.expected_result = Excel_Utils.read_data(excel_path, sheet_name, i, 4)

            #enter email

            self.log.info(f"Entering email:{self.email}")
            self.lp.enter_email(self.email)

            self.log.info(f"Entering password")
            self.lp.enter_password(self.password)

            self.log.info("Clinking on login button")
            self.lp.click_submit()

            self.log.info("Checking login status")
            if self.lp.verify_menu() == "Pass":
                self.log.info("Login pass")
                self.log.info("writing data into excel  file")
                Excel_Utils.write_data(excel_path, sheet_name, i, 5, 'login_pass')
                self.log.info("Click on menu button")
                self.lp.click_menu()
                self.log.info("Click on logout button")
                self.lp.click_logout()

                self.driver.save_screenshot(f".\\Screenshots\\User_Login_pass{self.email}.png")
                self.log.info("TestCase test_Credkart_login_excel_005 is pass")
                actual_result = 'login_pass'
            else:
                self.log.info("Login fail")
                self.log.info("Taking screenshot for login fail")
                self.driver.save_screenshot(f".\\Screenshots\\User_Login_fail{self.email}.png")
                actual_result = 'login_fail'

            self.log.info("writing data into excel  file")
            Excel_Utils.write_data(excel_path, sheet_name, i, 5, actual_result)

            if self.expected_result == actual_result :
                test_case_status = "Pass"

            else:
                test_case_status = "Fail"
            result_list.append(test_case_status)
            Excel_Utils.write_data(excel_path, sheet_name, i, 6, test_case_status)


        if  "fail" not in result_list :
            self.log.info("All testcases are passed")
            self.log.info("Taking screenshot for login pass")
            assert True



        else:
            self.log.info("some testcases are failed")
            self.log.info("TestCase test_Credkart_login_excel_005 is fail")

            assert False

        self.log.info("TestCase test_Credkart_login_excel_005 is completed")



# pytest  -n auto --html=HTMLReports/my_report.html --browser chrome
# pytest  -n auto --html=HTMLReports/my_report.html --browser chrome -k "test_Credkart_login_excel_005"
# pytest -v -s --alluredir="AllureReports"

# now end the test cases push on github
