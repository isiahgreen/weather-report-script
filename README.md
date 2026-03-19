# weather-report-script
This script is to automate weather report through task scheduler.
shows the weather for city's and temperature in celcius.

1. Make Sure Python Is Installed

Open Command Prompt and run:

python --version

You should see something like:

Python 3.13.x

If Python isn’t installed, install it from https://python.org
 and check “Add Python to PATH.”

2. Install the Required Library

Your script uses requests, so install it first.

In Command Prompt:

pip install requests
3. Save the Python Script

Open Notepad

Paste your script:

import requests

city = "Atlanta"
url = f"https://wttr.in/{city}?format=3"

print(requests.get(url).text)

Click File → Save As

Save it as:

weather_script.py

Example location:

C:\Scripts\weather_script.py
4. Test the Script First

Before scheduling it, make sure it works.

Open Command Prompt:

python C:\Scripts\weather_script.py

You should see output like:

Atlanta: 🌦️ 72°F
5. Open Task Scheduler

Press Windows Key

Search for Windows Task Scheduler

Open it

6. Create the Automated Task

Click:

Create Basic Task

Name it:

Daily Weather Check

Click Next.

7. Choose When It Runs

Example options:

Daily

When I log on

Every hour

Example:

Daily at 7:00 AM

Click Next.

8. Choose the Action

Select:

Start a Program

Click Next.

9. Enter Program Details

Program/script

python

Add arguments

C:\Scripts\weather_script.py

Click Next → Finish.

10. Test the Task

Inside Task Scheduler:

Find your task

Right-click it

Click:

Run

If working correctly, the script will run.
