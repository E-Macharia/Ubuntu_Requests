#  Ubuntu-Inspired Image Fetcher

## Overview
This is a Python script that fetches images from the web and saves them locally, inspired by the Ubuntu philosophy of **community and sharing**.  

The program:  
- Prompts the user for an image URL  
- Creates a `Fetched_Images/` folder if it doesn’t exist  
- Downloads and saves the image in binary mode  
- Handles network and file errors gracefully  

---

## Usage
1. Clone this repository and navigate into it.
2. Install requirements:
   ```bash
   pip install requests
