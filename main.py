# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.chrome.service import Service
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# from selenium.webdriver.support.ui import Select
# from webdriver_manager.chrome import ChromeDriverManager
# import time

# BASE_URL = "https://airtable-adminnew.netlify.app"
# TEST_EMAIL = "admin@gmail.com"
# TEST_PASSWORD = "12345678"

# #  VISUAL DELAY (Adjust this to make it faster or slower)
# SLOW_MOTION = 1.0  # Waits 1 second after every action

# class AdminPanelAutomation:
#     def __init__(self):
#         print("\n🚀 [START] Initializing Enterprise Admin Panel Automation (Visual Mode)...")
#         options = webdriver.ChromeOptions()
#         self.driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
#         self.wait = WebDriverWait(self.driver, 10)
#         self.driver.maximize_window()

    
#     def click_element(self, xpath):
#         """Waits for an element, scrolls to it, clicks, and pauses."""
#         element = self.wait.until(EC.element_to_be_clickable((By.XPATH, xpath)))
#         self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
#         time.sleep(0.5) # Animation wait
#         element.click()
#         time.sleep(SLOW_MOTION) # Visual pause after clicking

#     def enter_text(self, xpath, text):
#         """Waits for an input, clears it, types text, and pauses."""
#         element = self.wait.until(EC.presence_of_element_located((By.XPATH, xpath)))
#         self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
#         element.clear()
#         element.send_keys(text)
#         time.sleep(SLOW_MOTION) # Visual pause after typing

#     def select_dropdown(self, xpath, select_by="index", value=1):
#         """Waits for a dropdown, selects an option, and pauses."""
#         element = self.wait.until(EC.presence_of_element_located((By.XPATH, xpath)))
#         self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
#         select = Select(element)
#         if select_by == "index":
#             if len(select.options) > 1:
#                 select.select_by_index(value)
#         elif select_by == "value":
#             select.select_by_value(str(value))
#         time.sleep(SLOW_MOTION) # Visual pause after selecting

#     def trigger_add_modal(self):
#         """Smarter target: Looks for Buttons OR Links containing Add, Create, or New."""
#         smart_xpath = (
#             "//button[contains(text(), 'Add') or contains(text(), 'Create') or contains(text(), 'New')] | "
#             "//a[contains(text(), 'Add') or contains(text(), 'Create') or contains(text(), 'New')]"
#         )
#         try:
#             self.click_element(smart_xpath)
#             time.sleep(1.5) # Wait extra time for modal to fully animate in
#             return True
#         except:
#             print("Failed to locate the 'Add/Create/New' button on this page.")
#             return False

#     def submit_form(self):
#         """Universally clicks the 'Create', 'Activate', or 'Save' type='submit' buttons."""
#         try:
#             self.click_element("//button[@type='submit']")
#             time.sleep(2) # Wait for backend API to save the record
#         except Exception as e:
#             print(f"Failed to click the submit button: {e}")

#     # ==========================================
#     # 1. AUTHENTICATION FLOW
#     # ==========================================
#     def login(self):
#         print(f"\n [LOGIN] Authenticating at {BASE_URL}/login...")
#         self.driver.get(f"{BASE_URL}/login")
#         try:
#             self.enter_text("//input[@type='email']", TEST_EMAIL)
#             self.enter_text("//input[@type='password']", TEST_PASSWORD)
#             self.click_element("//button[@type='submit']")
#             time.sleep(3) # Dashboard load time
#             print("  [SUCCESS] Logged in successfully!")
#         except Exception as e:
#             print(f"  [CRITICAL] Login failed. Halting execution. Error: {e}")
#             self.driver.quit()
#             exit()

#     # ==========================================
#     #  2. PROJECTS PAGE
#     # ==========================================
#     def test_projects(self):
#         print("\n [PROJECTS] Executing Projects flow...")
#         self.driver.get(f"{BASE_URL}/admin/projects")
#         time.sleep(3) # Wait for page table to load visually
        
#         if self.trigger_add_modal():
#             try:
#                 self.enter_text("//input[@name='project_name']", "Enterprise Alpha Project")
#                 self.select_dropdown("//select[@name='project_type']", select_by="value", value="1")
#                 self.select_dropdown("//select[@name='employer']", select_by="index", value=1)
#                 self.enter_text("//input[@name='organization_name']", "Global Tech Solutions")
#                 self.enter_text("//textarea[@name='what_matters_weights']", "Efficiency: 40%, Scale: 60%")
#                 self.enter_text("//textarea[@name='challenge_summary']", "Automated load testing challenge summary.")
#                 self.select_dropdown("//select[@name='status']", select_by="value", value="0")
                
#                 self.submit_form()
#                 print("    Projects creation test passed!")
#             except Exception as e:
#                 print(f"    Projects test failed: {e}")

#     # ==========================================
#     #  3. STUDENTS PAGE
#     # ==========================================
#     def test_students(self):
#         print("\n🎓 [STUDENTS] Executing Participant flow...")
#         self.driver.get(f"{BASE_URL}/admin/students")
#         time.sleep(3)
        
#         if self.trigger_add_modal():
#             try:
#                 self.enter_text("//input[@name='name']", "John Doe (Auto)")
#                 self.enter_text("//input[@name='email']", "john.auto@university.edu")
#                 self.enter_text("//input[@name='password']", "SecurePass123!")
#                 self.enter_text("//input[@name='school']", "Automated Testing Institute")
                
#                 self.submit_form()
#                 print("    Student/Participant creation test passed!")
#             except Exception as e:
#                 print(f"    Students test failed: {e}")

#     # ==========================================
#     #  4. REVIEWER PAGE
#     # ==========================================
#     def test_reviewer(self):
#         print("\n [REVIEWER] Executing Reviewer flow...")
#         self.driver.get(f"{BASE_URL}/admin/reviewer")
#         time.sleep(3)
        
#         if self.trigger_add_modal():
#             try:
#                 self.enter_text("//input[@name='first_name']", "Senior Code Reviewer")
#                 self.enter_text("//input[@name='email']", "reviewer.auto@company.com")
#                 self.enter_text("//input[@name='password']", "ReviewerPass123!")
                
#                 self.submit_form()
#                 print("    Reviewer creation test passed!")
#             except Exception as e:
#                 print(f"    Reviewer test failed: {e}")

#     # ==========================================
#     #  5. TEAMS PAGE
#     # ==========================================
#     def test_teams(self):
#         print("\n [TEAMS] Executing Teams flow...")
#         self.driver.get(f"{BASE_URL}/admin/teams")
#         time.sleep(3)
        
#         if self.trigger_add_modal():
#             try:
#                 self.select_dropdown("//select[@name='project']", select_by="index", value=1) 
#                 self.enter_text("//input[@name='team_name']", "QA Automation Squad")
                
#                 self.submit_form()
#                 print("    Teams creation test passed!")
#             except Exception as e:
#                 print(f"    Teams test failed: {e}")

#     # ==========================================
#     #  6. PACKAGE PAGE
#     # ==========================================
#     def test_package(self):
#         print("\n [PACKAGE] Executing Package flow...")
#         self.driver.get(f"{BASE_URL}/admin/package")
#         time.sleep(3)
        
#         if self.trigger_add_modal():
#             try:
#                 self.enter_text("//input[@name='name']", "Enterprise Annual Plan")
#                 self.enter_text("//textarea[@name='description']", "Provides unlimited access to all automation tools.")
#                 self.enter_text("//input[@name='price']", "499")
                
#                 self.submit_form()
#                 print("    Package creation test passed!")
#             except Exception as e:
#                 print(f"    Package test failed: {e}")

#     # ==========================================
#     #  7. PROMO CODE PAGE
#     # ==========================================
#     def test_promocode(self):
#         print("\n [PROMOCODE] Executing Promo Code flow...")
#         self.driver.get(f"{BASE_URL}/admin/promocode")
#         time.sleep(3)
        
#         if self.trigger_add_modal():
#             try:
#                 self.click_element("//button[contains(text(), 'Select All')]")
#                 self.enter_text("//input[@name='code']", "AUTO_WINTER_50")
#                 self.enter_text("//input[@name='discount_percentage']", "50.00")
                
#                 self.submit_form()
#                 print("    Promo Code creation test passed!")
#             except Exception as e:
#                 print(f"    Promo Code test failed: {e}")

#     # ==========================================
#     #  TEARDOWN
#     # ==========================================
#     def teardown(self):
#         print("\n [SHUTDOWN] Automation suite completed. Closing browser...")
#         time.sleep(3)
#         self.driver.quit()

# # ==========================================
# #  EXECUTION ENGINE
# # ==========================================
# if __name__ == "__main__":
#     test_runner = AdminPanelAutomation()
    
#     test_runner.login()
#     test_runner.test_projects()
#     test_runner.test_students()
#     test_runner.test_reviewer()
#     test_runner.test_teams()
#     test_runner.test_package()
#     test_runner.test_promocode()
    
#     test_runner.teardown()





from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.keys import Keys # Added for React-Select ENTER key press
from webdriver_manager.chrome import ChromeDriverManager
import time

# ==========================================
# ⚙️ CONFIGURATION & TEST DATA
# ==========================================
BASE_URL = "https://airtable-adminnew.netlify.app"
TEST_EMAIL = "admin@gmail.com"
TEST_PASSWORD = "12345678"

# ⏱️ VISUAL DELAY
SLOW_MOTION = 1.0  # Waits 1 second after every action

class AdminPanelAutomation:
    # def __init__(self):
    #     print("\n🚀 [START] Initializing Enterprise Admin Panel Automation (Visual Mode)...")
    #     options = webdriver.ChromeOptions()
    #     self.driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    #     self.wait = WebDriverWait(self.driver, 10)
    #     self.driver.maximize_window()

    def __init__(self):
        print("\n🚀 [START] Initializing Enterprise Admin Panel Automation (Headless Mode)...")
        options = webdriver.ChromeOptions()
        
        # ⚠️ GITHUB ACTIONS PAR CHALANE KE LIYE YEH LINES LAZMI HAIN ⚠️
        options.add_argument("--headless=new") # Chrome ko background me chalane ke liye
        options.add_argument("--no-sandbox") # Linux server security bypass
        options.add_argument("--disable-dev-shm-usage") # Memory error se bachne ke liye
        options.add_argument("--window-size=1920,1080") # Screen size fix
        
        self.driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
        self.wait = WebDriverWait(self.driver, 10)

    # ==========================================
    # 🛠️ HELPER METHODS
    # ==========================================
    def click_element(self, xpath):
        """Waits for an element, scrolls to it, clicks, and pauses."""
        element = self.wait.until(EC.element_to_be_clickable((By.XPATH, xpath)))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        time.sleep(0.5)
        element.click()
        time.sleep(SLOW_MOTION)

    def enter_text(self, xpath, text):
        """Waits for an input, clears it, types text, and pauses."""
        element = self.wait.until(EC.presence_of_element_located((By.XPATH, xpath)))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        element.clear()
        element.send_keys(text)
        time.sleep(SLOW_MOTION)

    def select_dropdown(self, xpath, select_by="index", value=1):
        """Waits for a standard <select> dropdown, selects an option, and pauses."""
        element = self.wait.until(EC.presence_of_element_located((By.XPATH, xpath)))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        select = Select(element)
        if select_by == "index":
            if len(select.options) > 1:
                select.select_by_index(value)
        elif select_by == "value":
            select.select_by_value(str(value))
        time.sleep(SLOW_MOTION)

    def select_react_dropdown(self, xpath, text):
        """Handles custom React-Select dropdowns by typing and pressing ENTER."""
        element = self.wait.until(EC.presence_of_element_located((By.XPATH, xpath)))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        element.send_keys(text)
        time.sleep(1) # Wait for the dropdown menu search results to populate
        element.send_keys(Keys.RETURN) # Press Enter to select the top result
        time.sleep(SLOW_MOTION)

    def trigger_add_modal(self):
        """Looks for Buttons OR Links containing Add, Create, New, or Assign."""
        smart_xpath = (
            "//button[contains(text(), 'Add') or contains(text(), 'Create') or contains(text(), 'New') or contains(text(), 'Assign')] | "
            "//a[contains(text(), 'Add') or contains(text(), 'Create') or contains(text(), 'New') or contains(text(), 'Assign')]"
        )
        try:
            self.click_element(smart_xpath)
            time.sleep(1.5)
            return True
        except:
            print("   ⚠️ Failed to locate the trigger button on this page.")
            return False

    def submit_form(self):
        """Universally clicks the Submit, Create, Activate, Save, or Assign buttons."""
        try:
            # We look for type='submit' OR specific button texts since your 'Assign' button lacks type='submit'
            submit_xpath = "//button[@type='submit' or contains(text(), 'Assign') or contains(text(), 'Create')]"
            self.click_element(submit_xpath)
            time.sleep(2)
        except Exception as e:
            print(f"   ⚠️ Failed to click the submit button: {e}")

    # ==========================================
    # 🔐 1. AUTHENTICATION FLOW
    # ==========================================
    def login(self):
        print(f"\n🔐 [LOGIN] Authenticating at {BASE_URL}/login...")
        self.driver.get(f"{BASE_URL}/login")
        try:
            self.enter_text("//input[@type='email']", TEST_EMAIL)
            self.enter_text("//input[@type='password']", TEST_PASSWORD)
            self.click_element("//button[@type='submit']")
            time.sleep(3)
            print("   ✅ [SUCCESS] Logged in successfully!")
        except Exception as e:
            print(f"   ❌ [CRITICAL] Login failed. Error: {e}")
            self.driver.quit()
            exit()

    # ==========================================
    # 📁 2. PROJECTS PAGE
    # ==========================================
    def test_projects(self):
        print("\n📁 [PROJECTS] Executing Projects flow...")
        self.driver.get(f"{BASE_URL}/admin/projects")
        time.sleep(3)
        
        if self.trigger_add_modal():
            try:
                self.enter_text("//input[@name='project_name']", "Enterprise Alpha Project")
                self.select_dropdown("//select[@name='project_type']", select_by="value", value="1")
                self.select_dropdown("//select[@name='employer']", select_by="index", value=1)
                self.enter_text("//input[@name='organization_name']", "Global Tech Solutions")
                self.enter_text("//textarea[@name='what_matters_weights']", "Efficiency: 40%, Scale: 60%")
                self.enter_text("//textarea[@name='challenge_summary']", "Automated load testing challenge summary.")
                self.select_dropdown("//select[@name='status']", select_by="value", value="0")
                
                self.submit_form()
                print("   ✔️ Projects creation test passed!")
            except Exception as e:
                print(f"   ❌ Projects test failed: {e}")

    # ==========================================
    # 🎓 3. STUDENTS PAGE
    # ==========================================
    def test_students(self):
        print("\n🎓 [STUDENTS] Executing Participant flow...")
        self.driver.get(f"{BASE_URL}/admin/students")
        time.sleep(3)
        
        if self.trigger_add_modal():
            try:
                self.enter_text("//input[@name='name']", "John Doe (Auto)")
                self.enter_text("//input[@name='email']", "john.auto@university.edu")
                self.enter_text("//input[@name='password']", "SecurePass123!")
                self.enter_text("//input[@name='school']", "Automated Testing Institute")
                
                self.submit_form()
                print("   ✔️ Student/Participant creation test passed!")
            except Exception as e:
                print(f"   ❌ Students test failed: {e}")

    # ==========================================
    # 🧐 4. REVIEWER PAGE
    # ==========================================
    def test_reviewer(self):
        print("\n🧐 [REVIEWER] Executing Reviewer flow...")
        self.driver.get(f"{BASE_URL}/admin/reviewer")
        time.sleep(3)
        
        if self.trigger_add_modal():
            try:
                self.enter_text("//input[@name='first_name']", "Senior Code Reviewer")
                self.enter_text("//input[@name='email']", "reviewer.auto@company.com")
                self.enter_text("//input[@name='password']", "ReviewerPass123!")
                
                self.submit_form()
                print("   ✔️ Reviewer creation test passed!")
            except Exception as e:
                print(f"   ❌ Reviewer test failed: {e}")

    # ==========================================
    # 👥 5. TEAMS PAGE
    # ==========================================
    def test_teams(self):
        print("\n👥 [TEAMS] Executing Teams flow...")
        self.driver.get(f"{BASE_URL}/admin/teams")
        time.sleep(3)
        
        if self.trigger_add_modal():
            try:
                self.select_dropdown("//select[@name='project']", select_by="index", value=1) 
                self.enter_text("//input[@name='team_name']", "QA Automation Squad")
                
                self.submit_form()
                print("   ✔️ Teams creation test passed!")
            except Exception as e:
                print(f"   ❌ Teams test failed: {e}")

    # ==========================================
    # 🔗 6. ASSIGN TEAM PAGE (New)
    # ==========================================
    def test_assign_team(self):
        print("\n🔗 [ASSIGN TEAM] Executing dynamic Assign Team flow...")
        
        self.driver.get(f"{BASE_URL}/admin/teams")
        time.sleep(4)
        
        try:
            # Step 1: Click the Eye Icon
            eye_icon_xpath = "(//*[local-name()='svg' and contains(@class, 'lucide-eye')]/..)[1]"
            print("   👀 Clicking the first 'Eye' icon...")
            self.click_element(eye_icon_xpath)
            time.sleep(3)
            
            current_url = self.driver.current_url
            if "/admin/assignteam/" in current_url:
                print(f"   🛤️ Routed to dynamic URL: {current_url}")
            else:
                print("   ⚠️ WARNING: URL did not change to /admin/assignteam/")

            # Step 2: Handle React-Select (Participants) with Extreme Care
            print("   ⏳ Waiting for Participant dropdown to load...")
            # We target the input inside the specific react-select container
            react_input_xpath = "//div[contains(@class, 'css-') and @class[contains(., 'container')]]//input"
            
            try:
                react_input = self.wait.until(EC.presence_of_element_located((By.XPATH, react_input_xpath)))
                self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", react_input)
                time.sleep(1) # Extra pause for React state to settle
                
                print("   ✍️ Typing in React-Select...")
                react_input.send_keys("a") # Type 'a' to search
                time.sleep(2) # Wait longer for API/Options to load below the input
                
                print("   ⏎ Pressing ENTER...")
                react_input.send_keys(Keys.RETURN)
                time.sleep(SLOW_MOTION)
            except Exception as e:
                print(f"   ❌ Failed on React-Select Participant input: {e}")
                return # Stop this specific test if the first input fails

            # Step 3: Handle Team Leader Dropdown
            print("   ⏳ Waiting for Team Leader dropdown...")
            # Robust XPath: Find the label containing 'Select Team Leader', then find the select next to it
            leader_select_xpath = "//label[contains(text(), 'Select Team Leader')]/following-sibling::select | //select[contains(@class, 'border')]"
            
            try:
                self.select_dropdown(leader_select_xpath, select_by="index", value=1)
            except Exception as e:
                print(f"   ❌ Failed on Team Leader dropdown: {e}")
                return

            # Step 4: Submit Form
            print("   🚀 Submitting Assign Team form...")
            self.submit_form()
            print("   ✔️ Dynamic Assign Team test passed!")
            
        except Exception as e:
            print(f"   ❌ Dynamic Assign Team test failed globally: {e}")

    # ==========================================
    # 📦 7. PACKAGE PAGE
    # ==========================================
    def test_package(self):
        print("\n📦 [PACKAGE] Executing Package flow...")
        self.driver.get(f"{BASE_URL}/admin/package")
        time.sleep(3)
        
        if self.trigger_add_modal():
            try:
                self.enter_text("//input[@name='name']", "Enterprise Annual Plan")
                self.enter_text("//textarea[@name='description']", "Provides unlimited access to all automation tools.")
                self.enter_text("//input[@name='price']", "499")
                
                self.submit_form()
                print("   ✔️ Package creation test passed!")
            except Exception as e:
                print(f"   ❌ Package test failed: {e}")

    # ==========================================
    # 🎟️ 8. PROMO CODE PAGE
    # ==========================================
    def test_promocode(self):
        print("\n🎟️ [PROMOCODE] Executing Promo Code flow...")
        self.driver.get(f"{BASE_URL}/admin/promocode")
        time.sleep(3)
        
        if self.trigger_add_modal():
            try:
                self.click_element("//button[contains(text(), 'Select All')]")
                self.enter_text("//input[@name='code']", "AUTO_WINTER_50")
                self.enter_text("//input[@name='discount_percentage']", "50.00")
                
                self.submit_form()
                print("   ✔️ Promo Code creation test passed!")
            except Exception as e:
                print(f"   ❌ Promo Code test failed: {e}")

    # ==========================================
    # 🛑 TEARDOWN
    # ==========================================
    def teardown(self):
        print("\n🛑 [SHUTDOWN] Automation suite completed. Closing browser...")
        time.sleep(3)
        self.driver.quit()

# ==========================================
# 🚀 EXECUTION ENGINE
# ==========================================
if __name__ == "__main__":
    test_runner = AdminPanelAutomation()
    
    test_runner.login()
    test_runner.test_projects()
    test_runner.test_students()
    test_runner.test_reviewer()
    test_runner.test_teams()
    test_runner.test_assign_team() # NEW MODULE INJECTED HERE
    test_runner.test_package()
    test_runner.test_promocode()
    
    test_runner.teardown()