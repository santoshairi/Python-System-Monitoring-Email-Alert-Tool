import psutil
import logging
import time
from smtp_email import send_email_alert

# ================= CONFIG =================
CPU_THRESHOLD = 2        # %
RAM_THRESHOLD = 2        # %
DISK_THRESHOLD = 2      # %

DISK_PATH = "C:\\"
LOG_FILE = "system_monitor.log"

COOLDOWN_TIME = 300  # seconds (5 minutes)
last_alert_time = 0

# =============== LOGGING ==================
logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# ============== HELPERS ===================
def can_send_alert():
    global last_alert_time
    current_time = time.time()
    if current_time - last_alert_time > COOLDOWN_TIME:
        last_alert_time = current_time
        return True
    return False


# ============== CHECK FUNCTIONS ===========
def check_cpu():
    return psutil.cpu_percent(interval=1)


def check_ram():
    return psutil.virtual_memory().percent


def check_disk(path):
    return psutil.disk_usage(path).percent


# ================= MAIN ===================
def main():
    cpu = check_cpu()
    ram = check_ram()
    disk = check_disk(DISK_PATH)

    print(f"CPU: {cpu}% | RAM: {ram}% | Disk: {disk}%")

    alert_messages = []

    if cpu > CPU_THRESHOLD:
        alert_messages.append(f"CPU Usage  : {cpu}% (Threshold {CPU_THRESHOLD}%)")

    if ram > RAM_THRESHOLD:
        alert_messages.append(f"RAM Usage  : {ram}% (Threshold {RAM_THRESHOLD}%)")

    if disk > DISK_THRESHOLD:
        alert_messages.append(f"Disk Usage : {disk}% (Threshold {DISK_THRESHOLD}%)")

    if alert_messages:
        alert_body = "System Resource Alert 🚨\n\n" + "\n".join(alert_messages)

        logging.warning(alert_body)

        if can_send_alert():
            send_email_alert("System Alert 🚨", alert_body)
        else:
            logging.info("Alert suppressed due to cooldown")
    else:
        logging.info(
            f"System OK | CPU: {cpu}% | RAM: {ram}% | Disk: {disk}%"
        )


if __name__ == "__main__":
    main()
