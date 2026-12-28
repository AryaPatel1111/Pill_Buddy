# Pill Buddy

The desktop app for a smart pill dispenser, a robotics project from my master's at Arizona State in spring 2024. It's an early version, built with PyQt5.

![The medication screen, with a list of medications, their times and their dispenser slots](docs/medication-screen.png)

## What it does

- Add, edit and remove medications
- Give each one several daily times
- Assign it to a dispenser slot, with a check that stops two medications sharing a slot
- Save everything to a CSV file

## Run it

```
pip install PyQt5
python main.py
```

Log in with `demo` as both the employee ID and the password. It's a placeholder, not real security.

## Not finished

- The log screen, so its button is turned off
- The code that drives the dispenser hardware isn't in this repo
