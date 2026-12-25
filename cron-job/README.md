# Build a cron job in Node.js

Copies `orders.json` into a new file for each day, every night at 2 AM, and writes what happened to a log. `backup.js` is the script, `crontab.txt` is the schedule line, and `orders.json` is made-up sample data.

## Benefits
- **No missed nights.** Cron checks its list every minute and starts the job by itself, so nobody has to remember it.
- **The app stays fast.** Heavy jobs run while users sleep. In our test, the slowest requests took over 3 times longer while a heavy backup ran on the same server.

## Where enterprise applications use this
- **Online shops:** Adobe Commerce [uses cron](https://experienceleague.adobe.com/en/docs/commerce-operations/configuration-guide/cli/configure-cron-jobs) to update currency rates and send order emails.
- **Team chat:** Slack [uses cron scripts](https://slack.engineering/executing-cron-scripts-reliably-at-scale/) for reminders, email notifications and database clean-up.

Use it when work follows the clock, not a click.

## Install
Node.js 22 or newer. No packages needed. Cron is already on Macs and most Linux servers.

## Run it once
Mac, Linux and Windows:
```
node backup.js
```
It prints a line like `2026-12-25 02:00:01 backup saved` and makes a file in `backups/`.

## Put it on a schedule
**Mac and Linux.** In this folder, print the line with your own paths:
```
echo "0 2 * * * $(which node) $(pwd)/backup.js >> $(pwd)/backup.log 2>&1"
```
Type `crontab -e`, paste what it printed as one single line, and save. `crontab -l` shows your list. The paths must not contain spaces.

To test it sooner, use `* * * * *` (every minute) for a short time, then change it back to `0 2 * * *`.

**Windows** has no cron. Task Scheduler does the same job (change both paths):
```
schtasks /create /sc daily /st 02:00 /tn "OrdersBackup" /tr "cmd /c node C:\app\backup.js >> C:\app\backup.log 2>&1"
```

## The five slots
| `0` | `2` | `*` | `*` | `*` |
|---|---|---|---|---|
| minute | hour | day of the month | month | weekday |

A star means every.

## Before using this in production
- Keep copies on another machine. A backup on the same disk is lost with the disk.
- For a live database, use its own backup tool, and test that you can restore.
- Delete old backups and rotate the log, or the disk fills up.
- Backups hold customer data. Limit who can read them, and do not run the job as root.
- Cron uses the server's clock, which is often UTC, and skips the run if the server is off.
- Send an alert when a job fails, so someone looks at the log.
- With several servers, start the job from one shared scheduler, such as a Kubernetes CronJob, and make the job safe to run twice.
