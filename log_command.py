#!/usr/bin/env python3
# Simple Linux command logger
command = input("Enter a Linux command you learned today: ")
with open("commands.txt", "a") as f:
    f.write(command + "\n")
print("Command logged successfully!")
