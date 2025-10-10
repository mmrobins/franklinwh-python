#!/usr/bin/env python3
import os
from franklinwh import TokenFetcher, Client, Mode

# Your credentials from environment variables
EMAIL = os.getenv("FRANKLIN_EMAIL", "matt@mattrobinson.net")
PASSWORD = os.getenv("FRANKLIN_PASSWORD")
GATEWAY_ID = os.getenv("FRANKLIN_GATEWAY_ID")

if not PASSWORD:
    raise ValueError("FRANKLIN_PASSWORD environment variable is required")
if not GATEWAY_ID:
    raise ValueError("FRANKLIN_GATEWAY_ID environment variable is required")

# Initialize client
fetcher = TokenFetcher(EMAIL, PASSWORD)
client = Client(fetcher, GATEWAY_ID)

# Pre-defined functions for your schedule
def set_morning_mode():
    """6:50 AM - Self-consumption with 65% SOC"""
    client.set_mode(Mode.self_consumption(soc=65))
    print("Set morning mode: Self-consumption with 65% SOC")

def set_afternoon_mode():
    """4:55 PM - Self-consumption with 35% SOC"""
    client.set_mode(Mode.self_consumption(soc=35))
    print("Set afternoon mode: Self-consumption with 35% SOC")

def set_evening_mode():
    """10:00 PM - Self-consumption with 95% SOC"""
    client.set_mode(Mode.self_consumption(soc=95))
    print("Set evening mode: Self-consumption with 95% SOC")

# Additional utility functions
def get_current_mode():
    """Get current battery mode and SOC setting"""
    try:
        mode_info = client.get_mode()
        print(f"Current mode: {mode_info}")
        return mode_info
    except KeyError as e:
        print(f"Unknown mode ID: {e}")
        # Get raw status to see what mode ID we have
        status = client._switch_status()
        print(f"Raw running mode: {status['runingMode']}")
        return status

def get_battery_stats():
    """Get current battery statistics"""
    stats = client.get_stats()
    print(f"Current SOC: {stats.current.battery_soc}%")
    print(f"Battery use: {stats.current.battery_use}W")
    print(f"Solar production: {stats.current.solar_production}W")
    print(f"Grid use: {stats.current.grid_use}W")
    print(f"Home load: {stats.current.home_load}W")
    return stats

def set_custom_mode(mode_type="self_consumption", soc=50):
    """Set a custom mode and SOC

    Args:
        mode_type: "time_of_use", "self_consumption", or "emergency_backup"
        soc: SOC percentage (0-100)
    """
    if mode_type == "time_of_use":
        client.set_mode(Mode.time_of_use(soc=soc))
    elif mode_type == "self_consumption":
        client.set_mode(Mode.self_consumption(soc=soc))
    elif mode_type == "emergency_backup":
        client.set_mode(Mode.emergency_backup(soc=soc))
    else:
        print("Invalid mode type. Use: time_of_use, self_consumption, or emergency_backup")
        return

    print(f"Set {mode_type} mode with {soc}% SOC")

print("Battery control loaded. Available functions:")
print("- set_morning_mode()     # 65% SOC self-consumption")
print("- set_afternoon_mode()   # 35% SOC self-consumption")
print("- set_evening_mode()     # 95% SOC self-consumption")
print("- get_current_mode()     # Check current mode")
print("- get_battery_stats()    # Get battery status")
print("- set_custom_mode(mode_type, soc)  # Set custom mode")
print("\nExample: set_afternoon_mode()")
