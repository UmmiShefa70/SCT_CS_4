# Safe Keystroke Logger

## Overview

This project demonstrates a **safe keystroke logging simulation** in Python. Instead of monitoring the system keyboard, it records only the text that a user voluntarily enters into the program and saves it to a log file with timestamps.

The project is intended for educational purposes to demonstrate file handling, user input, and logging concepts in cybersecurity.

## Features

* Accepts user input from the console
* Records each input with a timestamp
* Saves logs to a text file (`keystroke_log.txt`)
* Stops logging when the user enters `exit`
* Simple and beginner-friendly implementation

## Technologies Used

* Python 3
* `datetime` module

## Project Structure

```text
task4.py
keystroke_log.txt
README.md
```

## How to Run

Run the program:

```bash
python task4.py
```

or

```bash
py task4.py
```

## Sample Output

```text
Safe Keystroke Logger
Type text and press Enter.
Type 'exit' to stop.

Input: hello
Input: cybersecurity
Input: exit

Logging stopped.
Data saved to 'keystroke_log.txt'
```

## Sample Log File

```text
[2026-07-04 10:15:23] hello
[2026-07-04 10:15:40] cybersecurity
```

## Learning Outcomes

* File handling in Python
* User input processing
* Timestamp generation
* Logging concepts
* Basic cybersecurity awareness

## Disclaimer

This project is a **safe educational demonstration**. It does **not** capture or monitor real keyboard activity outside the program and should not be considered a system keylogger.

## Internship

Completed as part of the **SkillCraft Technology Cyber Security Internship**.
