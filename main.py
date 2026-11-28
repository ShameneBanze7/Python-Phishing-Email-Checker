# This is the entry point for my Phishing Email Checker Python application.
# I will use this file to read the email, run the rules and AI, and print the final report.

print("Python Phishing Email Checker is running!")

# main.py
import os
from rules import check_email

SAMPLES_FOLDER = "samples"


def main():
    for filename in sorted(os.listdir(SAMPLES_FOLDER)):
        if not filename.endswith(".txt"):
            continue
        path = os.path.join(SAMPLES_FOLDER, filename)
        with open(path, "r") as f:
            email_text = f.read()

        verdict, score, reasons = check_email(email_text)
        print("File:", filename)
        print("Verdict:", verdict, "(score " + str(score) + ")")
        for reason in reasons:
            print("  -", reason)
        print()


main()