# MikroTik Automated Backup (Python)

This project automates configuration backups for MikroTik routers (ROS v6 & v7) using Python and Netmiko.

## Features
- **SSH Key Authentication:** No passwords stored in scripts.
- **Multi-Version Support:** Handles compatibility issues between ROS v6 and v7.
- **Automated Organization:** Backups are saved in date-stamped folders.
- **Scalable:** Uses a CSV-based inventory for easy management of 200+ devices.

## Requirements
- Python 3.x
- Netmiko (`pip install netmiko`)

## Setup
1. Generate an SSH key and import it into your MikroTik routers.
2. Update `routers.csv` with your device IPs.
3. Run the script: `python mikrotik_backup.py`