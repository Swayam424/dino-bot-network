import undetected_chromedriver as uc
from selenium.webdriver.common.keys import Keys
import time
import base64
import numpy as np

def create_driver():
    options = uc.ChromeOptions()
    options.add_argument("--mute-audio")
    driver = uc.Chrome(options=options)
    return driver

def get_game_state(driver):
    script = """
    var canvas = document.querySelector('canvas');
    if (!canvas) return null;
    return canvas.toDataURL('image/png');
    """
    return driver.execute_script(script)

def check_obstacle(driver):
    script = """
    try {
        var runner = Runner.instance_;
        if (!runner) return false;
        var dino = runner.tRex;
        var obstacles = runner.horizon.obstacles;
        if (obstacles.length === 0) return false;
        var obstacle = obstacles[0];
        var dinoX = dino.xPos + dino.config.WIDTH;
        var obstacleX = obstacle.xPos;
        var distance = obstacleX - dinoX;
        return distance < 150 && distance > 0;
    } catch(e) {
        return false;
    }
    """
    return driver.execute_script(script)

def jump(body):
    body.send_keys(Keys.SPACE)

def run_bot(agent_id=1, duration=30):
    print(f"Agent {agent_id} starting...")
    driver = create_driver()
    driver.get("https://chromedino.com")
    time.sleep(3)
    body = driver.find_element("tag name", "body")
    body.click()
    time.sleep(1)
    body.send_keys(Keys.SPACE)
    
    start_time = time.time()
    score = 0
    jumps = 0
    
    while time.time() - start_time < duration:
        try:
            if check_obstacle(driver):
                jump(body)
                jumps += 1
                time.sleep(0.1)
            time.sleep(0.05)
            score += 1
        except Exception as e:
            print(f"Agent {agent_id} game over!")
            break
    
    driver.quit()
    result = {"agent_id": agent_id, "score": score, "jumps": jumps}
    print(f"Agent {agent_id} finished — Score: {score}, Jumps: {jumps}")
    return result

if __name__ == "__main__":
    run_bot(agent_id=1, duration=20)