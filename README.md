# Pill Buddy

The desktop app for a smart pill dispenser, a robotics project from my master's at Arizona State in spring 2024. It's an early version, built with PyQt5.

## What works

The medication screen (`ui/backend/change_medication.py`) lets you:

- add, edit and remove medications
- give each one several daily times
- assign it to a dispenser slot, with a check that stops two medications sharing a slot
- save everything to a CSV file

## Run it

```
pip install PyQt5
cd ui/backend
python change_medication.py
```

## Not finished

The login window and main menu are only sketched out, so `main.py` doesn't run yet. The code that drives the dispenser hardware isn't in this repo.
