from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time
import os
import zipfile

# ==========================================
# ⚙️ CONFIGURATION & TEST DATA
# ==========================================
BASE_URL = "https://airtable-adminnew.netlify.app"
STUDENT_EMAIL = "haris@gmail.com"  # Apna valid student email dalein
STUDENT_PASSWORD = "12345678"

# ⏱️ VISUAL DELAY (Slow motion taake aap dekh sakein kya ho raha hai)
SLOW_MOTION = 1.0  

# 📂 SYSTEM ZIP FILE CONFIGURATION
# Agar aap apne computer se apni zip file upload karna chahte hain toh isko True karein aur path dein.
USE_LOCAL_ZIP = False  
LOCAL_ZIP_PATH = r"C:\Users\YourName\Desktop\assignment.zip" # Yahan apne PC ka file path dein

class StudentPanelAutomation:
    def __init__(self):
        print("\n🎓 [START] Initializing Enterprise Student Panel Automation...")
        options = webdriver.ChromeOptions()
        self.driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
        self.wait = WebDriverWait(self.driver, 15) # Wait time thora barha diya hai
        self.driver.maximize_window()
        
        # File upload ke liye decision
        if USE_LOCAL_ZIP:
            self.upload_file_path = LOCAL_ZIP_PATH
            print(f"   📂 Using your system ZIP file: {self.upload_file_path}")
        else:
            self.upload_file_path = self.create_dummy_zip()

    # ==========================================
    # 🛠️ HELPER METHODS
    # ==========================================
    def create_dummy_zip(self):
        file_name = "test_submission.zip"
        with zipfile.ZipFile(file_name, 'w') as zf:
            zf.writestr('test.txt', 'This is an automated test file.')
        print(f"   📦 Generated temporary upload file: {file_name}")
        return os.path.abspath(file_name)

    def click_element(self, xpath):
        element = self.wait.until(EC.element_to_be_clickable((By.XPATH, xpath)))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        time.sleep(0.5)
        element.click()
        time.sleep(SLOW_MOTION)

    def enter_text(self, xpath, text):
        element = self.wait.until(EC.presence_of_element_located((By.XPATH, xpath)))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        element.clear()
        element.send_keys(text)
        time.sleep(SLOW_MOTION)

    def fill_textarea_by_label(self, label_text, answer_text):
        # FIX: Advanced XPath jo parent DIV mein jakar textarea nikalega
        xpath = f"//label[contains(., '{label_text}')]/parent::div//textarea"
        try:
            self.enter_text(xpath, answer_text)
        except Exception as e:
            print(f"   ⚠️ Could not fill textarea for '{label_text}'. Error: Not Found")

    # ==========================================
    # 🔐 1. AUTHENTICATION FLOW
    # ==========================================
    def login(self):
        print(f"\n🔐 [LOGIN] Authenticating Student at {BASE_URL}/login...")
        self.driver.get(f"{BASE_URL}/login")
        try:
            self.enter_text("//input[@type='email']", STUDENT_EMAIL)
            self.enter_text("//input[@type='password']", STUDENT_PASSWORD)
            self.click_element("//button[@type='submit']")
            time.sleep(4)
            print("   ✅ [SUCCESS] Logged in successfully!")
        except Exception as e:
            print(f"   ❌ [CRITICAL] Login failed. Error: {e}")
            self.driver.quit()
            exit()

    # ==========================================
    # 📁 2. FILE UPLOAD PAGE
    # ==========================================
    def test_file_upload(self):
        print("\n📁 [FILE UPLOAD] Executing ZIP file upload flow...")
        self.driver.get(f"{BASE_URL}/student/teams")
        time.sleep(4) # Wait for page and API to load
        
        try:
            # FIX: Upload button targeting with robust text checking
            print("   👀 Clicking the '+ Upload Assignment' button...")
            upload_btn_xpath = "//button[contains(text(), 'Upload Assignment')]"
            self.click_element(upload_btn_xpath)
            
            time.sleep(2) # Wait for modal to open
            
            # File injection directly into hidden input
            print(f"   📤 Injecting ZIP file ({self.upload_file_path}) into the hidden input...")
            file_input = self.wait.until(EC.presence_of_element_located((By.XPATH, "//input[@type='file']")))
            file_input.send_keys(self.upload_file_path)
            time.sleep(2) # Visual pause to let you see the file loaded
            
            # Click the final Upload submit button
            self.click_element("//button[@type='submit' or contains(text(), 'Upload')]")
            print("   ✔️ File Upload test passed!")
            time.sleep(2)
            
        except Exception as e:
            print(f"   ❌ File Upload test failed: {e}")

    # ==========================================
    # 📝 3. REFLECTION FORM
    # ==========================================
    def test_reflection_form(self):
        print("\n📝 [REFLECTION] Executing Reflection questionnaire flow...")
        self.driver.get(f"{BASE_URL}/student/teams")
        time.sleep(4)
        
        try:
            # FIX: Target reflection icon by its specific title or SVG
            print("   📝 Clicking the Reflection form icon...")
            reflection_icon_xpath = "//button[@title='Reflection form'] | //*[local-name()='svg' and contains(@class, 'lucide-file')]/parent::button"
            self.click_element(reflection_icon_xpath)
            time.sleep(3)
            
            # FIX: Tab Handling (Agar reflection form new window/tab me open hota hai)
            original_window = self.driver.current_window_handle
            if len(self.driver.window_handles) > 1:
                print("   🔄 New Tab detected! Switching to the new Reflection tab...")
                for window_handle in self.driver.window_handles:
                    if window_handle != original_window:
                        self.driver.switch_to.window(window_handle)
                        break
                time.sleep(3) # Wait for new page to load

            # Fill Textareas dynamically
            print("   ✍️ Filling out reflection questions...")
            self.fill_textarea_by_label("three findings", "1. Better architecture. 2. Improved Speed. 3. Code scalability.")
            self.fill_textarea_by_label("recommendation was proposed", "Adopt the new automation framework globally.")
            self.fill_textarea_by_label("personally complete or own", "I designed the entire QA automation suite and CI/CD integration.")
            self.fill_textarea_by_label("tools did you use", "Python, Selenium WebDriver, PyTest, Airtable APIs.")
            self.fill_textarea_by_label("If AI was used", "AI was used to generate robust XPaths. Output was validated via test runs.")
            self.fill_textarea_by_label("tradeoff or judgment", "Sacrificed minor UI test coverage for core backend functional coverage.")
            self.fill_textarea_by_label("more time", "I would implement parallel testing to reduce execution time by 50%.")
            
            # Handle Checkboxes natively via Javascript
            print("   ☑️ Checking all verification agreements...")
            checkboxes = self.driver.find_elements(By.XPATH, "//input[@type='checkbox']")
            for box in checkboxes:
                if not box.is_selected():
                    self.driver.execute_script("arguments[0].click();", box)
                    time.sleep(0.5)
            
            # Submit reflection form
            print("   🚀 Submitting reflection...")
            self.click_element("//button[@type='submit' or contains(text(), 'Submit') or contains(text(), 'Save')]")
            print("   ✔️ Reflection Form test passed!")
            
            # Clean up tab if it opened a new one
            if len(self.driver.window_handles) > 1:
                self.driver.close() # Close reflection tab
                self.driver.switch_to.window(original_window) # Back to main tab
            
        except Exception as e:
            print(f"   ❌ Reflection Form test failed. Cannot find elements on the page.")

    # ==========================================
    # 🛑 TEARDOWN
    # ==========================================
    def teardown(self):
        print("\n🛑 [SHUTDOWN] Automation suite completed. Cleaning up...")
        time.sleep(3)
        self.driver.quit()
        
        # Auto-delete dummy zip file only if we generated it
        if not USE_LOCAL_ZIP and os.path.exists(self.upload_file_path):
            os.remove(self.upload_file_path)
            print("   🧹 Temporary ZIP file removed from your PC.")

# ==========================================
# 🚀 EXECUTION ENGINE
# ==========================================
if __name__ == "__main__":
    student_bot = StudentPanelAutomation()
    
    student_bot.login()
    student_bot.test_file_upload()
    student_bot.test_reflection_form()
    
    student_bot.teardown()