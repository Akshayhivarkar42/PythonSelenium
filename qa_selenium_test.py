import logging
import time
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager

# Set up logging
logging.basicConfig(filename='Log_qa_selenium_test.log', level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Constants
url_to_be_tested = "https://www.lambdatest.com/selenium-playground/table-sort-search-demo"
search_text_to_verify = "New York"

@pytest.fixture(scope="module")
def setup_driver():
    # Set up Chrome WebDriver
    driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
    yield driver
    driver.quit()
    logger.info("Browser closed.")

def test_search_new_york(setup_driver):
    driver = setup_driver

    try:
        # Navigate to the website
        driver.get(url_to_be_tested)
        logger.info("Navigated to the website.")
        time.sleep(3)

        # Perform search operation
        search_field = driver.find_element(By.CSS_SELECTOR, "#example_filter > label > input[type=search]")
        search_field.send_keys(search_text_to_verify)
        logger.info(f"Searched for: {search_text_to_verify}")

        # Validate that the search results show 5 entries out of 24 total entries
        result_count_text = driver.find_element(By.CLASS_NAME, "dataTables_info").text
        logger.info(f"Result count text: {result_count_text}")

        assert "5" in result_count_text, f"Expected '5' entries, but found: {result_count_text}"
        assert "24" in result_count_text, f"Expected '24' total entries, but found: {result_count_text}"
        
        logger.info("Search results validated successfully.")

    except Exception as e:
        logger.error(f"An error occurred: {e}")
        pytest.fail(f"Test failed due to an exception: {e}")

if __name__ == "__main__":
    pytest.main()
