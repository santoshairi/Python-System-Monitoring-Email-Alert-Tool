# 🖥️ Python System Monitoring & Email Alert Tool

A Python-based system monitoring tool that tracks CPU, RAM, and Disk usage and sends email alerts when defined thresholds are exceeded.
Designed as a DevOps practice project focusing on monitoring, alerting, and secure configuration.
##
 ## Features 
   - Monitor CPU usage
   - Monitor RAM usage
   - Monitor Disk usage
   - Threshold-based alerting
   - Email notifications using SMTP (Gmail)
   - Secure credentials using environment variables
   - Modular & clean code structure
   - Logging for troubleshooting and audit

## Tech Stack

 - Language: Python 3
 - Libraries:
 - psutil – system metrics
 - smtplib & email – email alerts
 - Platform: Windows / Linux
 - Alerting: Gmail SMTP (App Password)

## Project Structure
 - monitor.py           Main monitoring logic
 - smtp_email.py        Email alert module
 - system_monitor.log   Log file (auto-created)


##  Prerequisites

 - Python 3.x installed
 - Internet connection (for SMTP)
 - Gmail account with App Password enabled
 - Install required dependency:
 - python -m pip install psutil

## Environment Variables Setup

Set the following environment variables (DO NOT hardcode credentials):

## Windows (PowerShell)
 - setx EMAIL_SENDER "your_email@gmail.com"
 - setx EMAIL_RECEIVER "receiver_email@gmail.com"
 - setx EMAIL_PASSWORD "your_gmail_app_password"

## Linux / macOS
 - export EMAIL_SENDER="your_email@gmail.com"
 - export EMAIL_RECEIVER="receiver_email@gmail.com"
 - export EMAIL_PASSWORD="your_gmail_app_password"


 Restart terminal after setting variables.

## Configuration (Thresholds)

Edit thresholds in monitor.py:

 - CPU_THRESHOLD = 75      # for testing you can set it 5%
 - RAM_THRESHOLD = 80      # for testing you can set it 5%
 - DISK_THRESHOLD = 85     # for testing you can set it 5%

## How to Run
- python monitor.py

- Sample Output

test 