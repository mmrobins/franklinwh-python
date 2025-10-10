#!/usr/bin/env python3
import os
import schedule
import time
from franklinwh import TokenFetcher, Client, Mode

# Your credentials from environment variables
EMAIL = os.getenv("FRANKLIN_EMAIL", "matt@mattrobinson.net")
PASSWORD = os.getenv("FRANKLIN_PASSWORD")
GATEWAY_ID = os.getenv("FRANKLIN_GATEWAY_ID")

if not PASSWORD:
    raise ValueError("FRANKLIN_PASSWORD environment variable is required")
if not GATEWAY_ID:
    raise ValueError("FRANKLIN_GATEWAY_ID environment variable is required")

fetcher = TokenFetcher(EMAIL, PASSWORD)
client = Client(fetcher, GATEWAY_ID)

def set_morning_mode():
    # Morning self-consumption mode
    client.set_mode(Mode.self_consumption(soc=65))
    print("Set morning mode: Self-consumption with 65% SOC")

def set_evening_mode():
    # Evening self-consumption mode
    client.set_mode(Mode.self_consumption(soc=95))
    print("Set evening mode: Self-consumption with 95% SOC")

def set_peak_hours():
    # Afternoon self-consumption mode
    client.set_mode(Mode.self_consumption(soc=35))
    print("Set afternoon mode: Self-consumption with 35% SOC")

# Schedule different SOC settings
schedule.every().day.at("06:50").do(set_morning_mode)    # 6:50 AM
schedule.every().day.at("16:55").do(set_peak_hours)     # 4:55 PM
schedule.every().day.at("22:00").do(set_evening_mode)   # 10:00 PM

print("Battery scheduler started. Scheduled times:")
print("06:50 - Morning mode: Self-consumption with 65% SOC")
print("16:55 - Afternoon mode: Self-consumption with 35% SOC")
print("22:00 - Evening mode: Self-consumption with 95% SOC")
print("\nPress Ctrl+C to stop...")

while True:
    schedule.run_pending()
    time.sleep(60)
