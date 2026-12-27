# Website Checker
This is my first project in my DevOps internship with SkillMe. It's a Python script that checks a list of websites, shows whether each one is up or down, and how long it took to reply.

## Why it matters
When a website stops working, someone needs to know quickly. This script is a simple way to check many sites at once.

## How it works
1. It reads the website addresses from `sites.txt`.
2. It sends a request to each one and waits up to 10 seconds.
3. It records the status code and response time in milliseconds.
4. A site is DOWN if the code is 400 or higher, or if there's no reply. One bad site does not stop the script.
5. It exits with 1 if any site is down, and 0 if all are up.

## How to install
You need Python and Git.

```
git clone https://github.com/toby-abbie/website-checker.git
cd website-checker
pip install -r requirements.txt
```

## How to run
```
python check.py
```

To check different sites, edit `sites.txt`, one address per line. You don't need to change the code.

## Output
![Output](screenshot.png)

## What I learned
I learned how to save and push work with Git, what status codes mean, how to handle errors so a script keeps running, and what exit codes are for.