from config.settings import LOG_FILE
from utils.helpers import current_time

def log_attack(message):
    with open(LOG_FILE, "a") as log_file:
        log_file.write(f"[{current_time()}] {message}\n")