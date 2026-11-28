# rules.py
# Each function looks for one red flag and returns (points, reason).
# If the flag isn't found, it returns (0, None).

URGENT_PHRASES = ["urgent", "immediately", "act now", "within 24 hours",
                  "will be closed", "suspended", "final warning", "verify your account"]
SENSITIVE_WORDS = ["password", "pin", "card number", "cvv", "bank details"]
GENERIC_GREETINGS = ["dear customer", "dear user", "dear client", "dear member"]
PRIZE_PHRASES = ["you have won", "claim your prize", "free gift", "lottery"]
SHORT_LINK_SITES = ["bit.ly", "tinyurl.com", "goo.gl", "t.co"]


def check_urgent_language(text):
    for phrase in URGENT_PHRASES:
        if phrase in text:
            return 2, "Uses urgent or threatening language ('" + phrase + "')"
    return 0, None


def check_sensitive_request(text):
    for word in SENSITIVE_WORDS:
        if word in text:
            return 3, "Asks for sensitive information ('" + word + "')"
    return 0, None


def check_generic_greeting(text):
    for greeting in GENERIC_GREETINGS:
        if greeting in text:
            return 1, "Generic greeting instead of your name"
    return 0, None


def check_prize_offer(text):
    for phrase in PRIZE_PHRASES:
        if phrase in text:
            return 2, "Offers a prize or reward"
    return 0, None


def check_suspicious_links(text):
    for site in SHORT_LINK_SITES:
        if site in text:
            return 3, "Contains a shortened link that hides the real website"
    if "http://" in text:
        return 1, "Contains a link that is not secure (http, not https)"
    return 0, None


ALL_RULES = [check_urgent_language, check_sensitive_request,
             check_generic_greeting, check_prize_offer, check_suspicious_links]


def check_email(email_text):
    text = email_text.lower()
    total = 0
    reasons = []
    for rule in ALL_RULES:
        points, reason = rule(text)
        if reason:
            total += points
            reasons.append(reason)

    if total >= 5:
        verdict = "PHISHING"
    elif total >= 3:
        verdict = "SUSPICIOUS"
    else:
        verdict = "SAFE"
    return verdict, total, reasons