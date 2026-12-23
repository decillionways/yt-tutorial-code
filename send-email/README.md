# Send an email with Python

No packages to install. It uses only Python's standard library.

## Run it

1. Turn on 2-Step Verification in your Google Account.
2. Create an app password at https://myaccount.google.com/apppasswords
3. In `send_email.py`, change `you@example.com` to your Gmail address and `friend@example.com` to the address you are sending to.
4. Save the app password in your terminal, then run the file.

Mac or Linux:

```
export APP_PASSWORD="your app password"
python3 send_email.py
```

Windows (PowerShell):

```
$env:APP_PASSWORD="your app password"
python send_email.py
```

Never put your app password in the code or upload it to GitHub.
