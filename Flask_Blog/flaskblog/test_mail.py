import os
import smtplib
import ssl

email_user = os.environ.get('EMAIL_USER')
email_pass = os.environ.get('EMAIL_PASS')

try:
    context = ssl.create_default_context()

    with smtplib.SMTP_SSL(
        'smtp.gmail.com',
        465,
        context=context,
        timeout=20
    ) as server:

        print("Connected to SMTP server")

        server.login(email_user, email_pass)

        print("SMTP authentication successful!")

except Exception as e:
    print("Error:", type(e).__name__)
    print("Details:", e)