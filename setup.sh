#!/bin/bash

echo "[*] Installing dependencies..."

sudo apt update
sudo apt install -y aircrack-ng wireless-tools net-tools python3-pip

pip3 install -r requirements.txt

sudo chmod +x rufuzz
sudo ln -sf "$PWD/rufuzz" /usr/local/bin/rufuzz

echo "[+] Setup completed."
echo "[+] The rufuzz command is now installed and available system-wide."
