import time
from pathlib import Path

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

CHROMEDRIVER_PATH = r"C:\Users\DELL\Downloads\chromedriver-win64\chromedriver-win64\chromedriver.exe"



def main():
    # Chrome driver
    options = Options()
    options.add_argument("--start-maximized")
    service = Service(CHROMEDRIVER_PATH)
    driver = webdriver.Chrome(service=service, options=options)

    try:
        html_file = Path(__file__).parent / "ad_player.html"
        url = html_file.as_uri()
        print(f"Opening: {url}")
        driver.get(url)

        time.sleep(60)  

        title = driver.title
        print("Page title:", title)
        assert "CTV Ad Player" in title, "Title does not contain 'CTV Ad Player'"

        video = driver.find_element(By.ID, "ad-video")
        assert video is not None, "Video element not found"

        time.sleep(2)
        duration = driver.execute_script("return arguments[0].duration;", video)
        print("Video duration (seconds):", duration)
        assert duration and duration > 0, "Invalid video duration"

        play_btn = driver.find_element(By.ID, "play-btn")
        play_btn.click()
        print("Clicked Play button")
        time.sleep(2)

        is_paused = driver.execute_script("return arguments[0].paused;", video)
        print("Is video paused after Play?:", is_paused)
        assert is_paused is False, "Video did not start playing"


        pause_btn = driver.find_element(By.ID, "pause-btn")
        pause_btn.click()
        print("Clicked Pause button")
        time.sleep(1)

        is_paused = driver.execute_script("return arguments[0].paused;", video)
        print("Is video paused after Pause?:", is_paused)
        assert is_paused is True, "Video did not pause"

        print("\n✅ All UI checks passed for CTV Ad Player!")

    finally:
        time.sleep(2)
        driver.quit()


if __name__ == "__main__":
    main()

