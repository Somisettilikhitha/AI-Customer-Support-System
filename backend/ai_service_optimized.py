
# ============================================================
# LIGHTWEIGHT AI CLASSIFICATION SERVICE
# Optimized for Render Free deployment
# ============================================================

print("Lightweight AI classification service initialized.")


# ============================================================
# CATEGORY DEFINITIONS
# ============================================================

CATEGORY_DEFINITIONS = {
    "Billing": "billing or payment questions",
    "Technical": "technical problems, errors, bugs or crashes",
    "Account": "login, password, registration or account problems",
    "Delivery": "delivery, shipping or tracking problems",
    "Refund": "refunds, reimbursements or returned payments",
    "Product": "product features, usage or availability",
    "General": "general customer support questions"
}


# ============================================================
# PRIORITY DEFINITIONS
# ============================================================

PRIORITY_DEFINITIONS = {
    "Low": "simple questions or minor inconvenience",
    "Medium": "normal customer support issues",
    "High": "serious issues requiring prompt attention",
    "Critical": "major outages, security incidents or severe loss"
}


# ============================================================
# KEYWORD HELPER
# ============================================================

def contains_any(text, keywords):
    return any(keyword in text for keyword in keywords)


# ============================================================
# RULE-BASED CATEGORY DETECTION
# ============================================================

def detect_category_by_rules(text):

    text = text.lower()

    refund_keywords = [
        "refund", "money back", "reimbursement",
        "return my payment", "charged twice",
        "duplicate charge", "duplicate payment",
        "wrong charge", "incorrect charge",
        "charged incorrectly"
    ]

    if contains_any(text, refund_keywords):
        return "Refund"

    billing_keywords = [
        "payment method", "payment methods",
        "pay with", "how can i pay",
        "payment option", "payment options",
        "credit card", "debit card", "paypal",
        "invoice", "billing", "billing amount",
        "transaction", "payment"
    ]

    if contains_any(text, billing_keywords):
        return "Billing"

    delivery_keywords = [
        "delivery", "shipping", "shipment",
        "package", "parcel", "track my order",
        "track my package", "tracking",
        "not arrived", "late delivery",
        "missing package", "shipping address"
    ]

    if contains_any(text, delivery_keywords):
        return "Delivery"

    account_keywords = [
        "login", "log in", "password",
        "forgot password", "username", "account",
        "sign up", "signup", "register",
        "registration", "profile",
        "profile update", "profile information",
        "account settings"
    ]

    if contains_any(text, account_keywords):
        return "Account"

    technical_keywords = [
        "crash", "crashes", "error", "bug",
        "not working", "doesn't work",
        "does not work", "application", "app",
        "website error", "upload failed",
        "upload failure", "system failure"
    ]

    if contains_any(text, technical_keywords):
        return "Technical"

    general_keywords = [
        "office address", "company address",
        "business address", "office location",
        "company location", "business location",
        "head office", "headquarters",
        "contact address", "contact information",
        "company information", "about the company"
    ]

    if contains_any(text, general_keywords):
        return "General"

    product_keywords = [
        "product feature", "product features",
        "product usage", "product information",
        "product availability", "available product"
    ]

    if contains_any(text, product_keywords):
        return "Product"

    return None


# ============================================================
# RULE-BASED PRIORITY DETECTION
# ============================================================

def detect_priority_by_rules(text):

    text = text.lower()

    critical_keywords = [
        "system outage", "service outage",
        "security breach", "security incident",
        "all users affected", "everyone affected",
        "major outage", "data breach",
        "data stolen", "severe financial loss"
    ]

    if contains_any(text, critical_keywords):
        return "Critical"

    high_keywords = [
        "charged twice", "duplicate charge",
        "money stolen", "cannot login",
        "can't login", "cannot log in",
        "can't log in", "account locked",
        "cannot access account",
        "can't access account",
        "payment failed", "payment failure",
        "completely broken",
        "application crashes", "app crashes",
        "security problem", "unauthorized access"
    ]

    if contains_any(text, high_keywords):
        return "High"

    medium_keywords = [
        "not working", "doesn't work",
        "does not work", "problem", "issue",
        "incorrect", "wrong information",
        "not being saved", "not saved",
        "changes are not saved",
        "changes not saved",
        "unable to update", "unable to change",
        "cannot update", "can't update",
        "unable to edit", "cannot edit",
        "can't edit", "profile update",
        "profile information", "update my profile",
        "updating my profile", "account settings",
        "unable to update account",
        "unable to change account",
        "late", "missing"
    ]

    if contains_any(text, medium_keywords):
        return "Medium"

    question_keywords = [
        "what", "how", "can i", "where",
        "which", "do you", "does"
    ]

    if contains_any(text, question_keywords):
        return "Low"

    return None


# ============================================================
# LIGHTWEIGHT SENTIMENT DETECTION
# ============================================================

def detect_sentiment(text):

    text = text.lower()

    positive_keywords = [
        "thank you", "thanks", "great",
        "excellent", "good", "happy",
        "satisfied", "helpful", "resolved",
        "working fine", "appreciate",
        "awesome", "perfect", "love it"
    ]

    negative_keywords = [
        "angry", "frustrated", "disappointed",
        "terrible", "bad", "worst", "unhappy",
        "upset", "annoyed", "not working",
        "doesn't work", "does not work",
        "failed", "failure", "broken",
        "issue", "problem", "complaint",
        "urgent", "ridiculous", "poor",
        "unable", "cannot", "can't",
        "refund", "charged twice", "late delivery"

        # Additional negative keywords
        "crash",
        "crashes",
        "not arrived",
        "have not received",
        "haven't received",
        "unable to",
        "cannot access",
        "can't access",
        "not received",
        "keeps failing"
    ]

    positive_count = sum(
        1 for word in positive_keywords if word in text
    )

    negative_count = sum(
        1 for word in negative_keywords if word in text
    )

    if positive_count > negative_count:
        return "Positive", 0.75

    if negative_count > positive_count:
        return "Negative", 0.75

    return "Neutral", 0.60


# ============================================================
# CLASSIFY TICKET
# ============================================================

def classify_ticket(title: str, description: str):

    ticket_text = (
        f"Customer support ticket.\n"
        f"Title: {title}\n"
        f"Description: {description}"
    )

    text_lower = ticket_text.lower()

    # CATEGORY

    category = detect_category_by_rules(text_lower)

    if category is None:
        category = "General"
        category_score = 0.60
    else:
        category_score = 0.90

    # PRIORITY

    priority = detect_priority_by_rules(text_lower)

    if priority is None:
        priority = "Medium"
        priority_score = 0.60
    else:
        priority_score = 0.90

    # SENTIMENT

    sentiment, sentiment_score = detect_sentiment(
        ticket_text
    )

    # INFORMATIONAL QUESTIONS

    informational_phrases = [
        "what payment methods",
        "what payment method",
        "how can i pay",
        "how do i create an account",
        "how can i create an account",
        "where can i track",
        "what is your",
        "how does"
    ]

    if contains_any(text_lower, informational_phrases):
        sentiment = "Neutral"
        sentiment_score = 0.90

    # CONFIDENCE

    confidence = (
        category_score
        + priority_score
        + sentiment_score
    ) / 3

    confidence = round(confidence, 4)

    return {
        "category": category,
        "priority": priority,
        "sentiment": sentiment,
        "confidence": confidence
    }


# ============================================================
# VALIDATE CLASSIFICATION RESULT
# ============================================================

def validate_classification_result(result: dict) -> dict:

    allowed_categories = set(CATEGORY_DEFINITIONS.keys())
    allowed_priorities = set(PRIORITY_DEFINITIONS.keys())

    allowed_sentiments = {
        "Positive",
        "Negative",
        "Neutral"
    }

    if not isinstance(result, dict):
        result = {}

    category = result.get("category")
    priority = result.get("priority")
    sentiment = result.get("sentiment")
    confidence = result.get("confidence")

    if category not in allowed_categories:
        category = "Technical"

    if priority not in allowed_priorities:
        priority = "Medium"

    if sentiment not in allowed_sentiments:
        sentiment = "Neutral"

    try:
        confidence = float(confidence)
    except (TypeError, ValueError):
        confidence = 0.0

    confidence = max(0.0, min(1.0, confidence))
    confidence = round(confidence, 4)

    return {
        "category": category,
        "priority": priority,
        "sentiment": sentiment,
        "confidence": confidence
    }


# ============================================================
# CONFIDENCE LEVEL
# ============================================================

def get_confidence_level(
    confidence: float | None
) -> str:

    if confidence is None:
        return "Low"

    try:
        confidence = float(confidence)
    except (TypeError, ValueError):
        return "Low"

    confidence = max(0.0, min(1.0, confidence))

    if confidence >= 0.80:
        return "High"

    if confidence >= 0.60:
        return "Medium"

    return "Low"


# ============================================================
# TEST CLASSIFICATION
# ============================================================

if __name__ == "__main__":

    test_tickets = [
        {
            "title": "Payment methods",
            "description": (
                "What payment methods can I use "
                "to pay for my order?"
            )
        },
        {
            "title": "Duplicate payment",
            "description": (
                "My card was charged twice "
                "for the same order. Please refund "
                "one payment."
            )
        },
        {
            "title": "Forgot password",
            "description": (
                "I forgot my password and cannot "
                "log into my account."
            )
        },
        {
            "title": "Application crashing",
            "description": (
                "The application crashes every time "
                "I try to upload a file."
            )
        },
        {
            "title": "Package not arrived",
            "description": (
                "My package was supposed to arrive "
                "yesterday but I still have not "
                "received it."
            )
        },
        {
            "title": "Office address",
            "description": (
                "What is your company's office address?"
            )
        },
        {
            "title": "Unable to update my profile",
            "description": (
                "I am trying to update my profile "
                "information, but the changes are not "
                "being saved."
            )
        }
    ]

    print("\n")
    print("=" * 70)
    print("AI CLASSIFICATION TEST")
    print("=" * 70)

    for number, ticket in enumerate(test_tickets, start=1):

        print("\n")
        print("=" * 70)
        print(f"TEST {number}")
        print("=" * 70)

        print("\nTitle:")
        print(ticket["title"])

        print("\nDescription:")
        print(ticket["description"])

        result = classify_ticket(
            ticket["title"],
            ticket["description"]
        )

        result = validate_classification_result(result)

        print("\nClassification Result:")
        print("-------------------------")

        print(f"Category: {result['category']}")
        print(f"Priority: {result['priority']}")
        print(f"Sentiment: {result['sentiment']}")
        print(f"Confidence: {result['confidence']}")

        print(
            "Confidence Level: "
            f"{get_confidence_level(result['confidence'])}"
        )

    print("\n")
    print("=" * 70)
    print("ALL CLASSIFICATION TESTS COMPLETED")
    print("=" * 70)
