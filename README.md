Scapy Network Scanner

## What is it?

This is a Python based network scanner that detects devices on a local network and identifies new MAC addresses as they appear.

This tool uses low level packet scanning to observe network activity in real time.

## Why did you build it?

I wanted to better understand how devices communicate on a network, and to explore basic concepts of cybersecurity.

Instead of only learning theory, I found it much more useful to see the devices appear and interact on a network, and log the ones that join.

## How is this structured?
- The script scans a target IP range on the local network.
- Devices are identified by their MAC addresses.
- Newly detected devices are tracked and displayed.
- The scan runs continuously to monitor changes, mostly devices that the scanner did not see on the previous run.

## Requirements
- Python 3.x
- scapy

## Installation:
Install dependencies:
pip install -r requirements.txt

## How do I run this?
sudo python scanner.py -t 192.168.1.1/24

## Note
- Root privileges are required for packet scanning
- You need to enter a target IP range to scan (ex: 192.168.1.1/24)

## Another note
- This tool is intended for learning and local network use only.
- Behavior may vary depending on operating system and network configuration.
- Tested on Linux

## What does this demonstrate?
- Basic network scanning
- MAC address detection
- Real-time monitoring of network changes
- Use of scapy for packet level interaction.

## Author
CGTechWorks
(Based on learning resources and adapted into a working implementation)