import smtplib
import datetime as dt
import time

# ---------------- EMAIL CONFIG ---------------- #
MY_EMAIL = ""
APP_PASSWORD = ""
TO_EMAIL = "" #type email details here

# ---------------- BIRTHDAY SETTINGS ---------------- #
BIRTHDAY_MONTH = 11
BIRTHDAY_DAY = 22

SEND_HOUR = 9
SEND_MINUTE = 0

# ---------------- MESSAGE ---------------- #
subject = "Happy Birthday 🎉"
body = """
Wishing you a day filled with happiness, laughter and success.
May this year bring new adventures and great achievements.

Happy Birthday!
"""

message = f"Subject:{subject}\n\n{body}"


# ---------------- FUNCTION ---------------- #
def send_email():
    with smtplib.SMTP("smtp.gmail.com", 587) as connection:
        connection.starttls()
        connection.login(MY_EMAIL, APP_PASSWORD)
        connection.sendmail(
            from_addr=MY_EMAIL,
            to_addrs=TO_EMAIL,
            msg=message
        )
    print("Birthday email sent!")


# ---------------- SCHEDULER LOOP ---------------- #
while True:
    now = dt.datetime.now()

    if (
        now.month == BIRTHDAY_MONTH and
        now.day == BIRTHDAY_DAY and
        now.hour == SEND_HOUR and
        now.minute == SEND_MINUTE
    ):
        send_email()
        break   # prevents sending multiple times

    time.sleep(30)   # check every 30 seconds
