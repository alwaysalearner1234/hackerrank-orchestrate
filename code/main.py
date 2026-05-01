import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

INPUT_PATH = os.path.join(BASE_DIR, "support_tickets", "support_tickets.csv")
OUTPUT_PATH = os.path.join(BASE_DIR, "support_tickets", "output.csv")


# -------------------------------
# 🔍 CLEAN TEXT
# -------------------------------
def preprocess(text):
    return str(text).lower().strip()


# -------------------------------
# 🧠 CLASSIFICATION LOGIC
# -------------------------------
def classify_ticket(text):
    t = preprocess(text)

    # ---- request type ----
    if any(word in t for word in ["bug", "error", "crash", "fail", "not working"]):
        request_type = "bug"
    elif any(word in t for word in ["feature", "add", "improve", "enhance"]):
        request_type = "feature_request"
    elif any(word in t for word in ["how to", "help", "issue", "problem"]):
        request_type = "product_issue"
    else:
        request_type = "invalid"

    # ---- product area ----
    if any(word in t for word in ["payment", "card", "transaction", "visa"]):
        product_area = "visa"
    elif any(word in t for word in ["claude", "ai", "model", "prompt"]):
        product_area = "claude"
    else:
        product_area = "hackerrank"

    # ---- escalation logic ----
    if any(word in t for word in ["fraud", "unauthorized", "refund", "security", "hack"]):
        status = "escalated"
    else:
        status = "replied"

    return request_type, product_area, status


# -------------------------------
# 💬 RESPONSE GENERATION
# -------------------------------
def generate_response(text, request_type, product_area, status):
    t = preprocess(text)

    if status == "escalated":
        return (
            "This request involves a sensitive issue (e.g., security or payment). "
            "We have escalated it to our support team for further investigation."
        )

    if product_area == "visa":
        return (
            "For payment-related issues, please verify your card details and transaction status. "
            "If the issue persists, contact your bank or support team."
        )

    if product_area == "claude":
        return (
            "For AI-related queries, ensure your prompt is clear and within usage guidelines. "
            "Try refining your input or reviewing documentation."
        )

    if product_area == "hackerrank":
        return (
            "For HackerRank issues, try re-running your code, checking constraints, "
            "and reviewing problem statements carefully."
        )

    return "We have reviewed your issue and provided guidance."


# -------------------------------
# 🧾 JUSTIFICATION
# -------------------------------
def generate_justification(text, request_type, product_area, status):
    return (
        f"Ticket classified as '{request_type}' under '{product_area}' "
        f"based on detected keywords and context. Status set to '{status}'."
    )


# -------------------------------
# 🚀 MAIN PIPELINE
# -------------------------------
def main():
    if not os.path.exists(INPUT_PATH):
        print("❌ Input file not found!")
        return

    df = pd.read_csv(INPUT_PATH)

    output_rows = []

    for _, row in df.iterrows():
        # Combine all fields into one text blob
        text = " ".join([str(v) for v in row.values])

        request_type, product_area, status = classify_ticket(text)

        response = generate_response(text, request_type, product_area, status)

        justification = generate_justification(
            text, request_type, product_area, status
        )

        output_rows.append({
            "status": status,
            "product_area": product_area,
            "response": response,
            "justification": justification,
            "request_type": request_type
        })

    output_df = pd.DataFrame(output_rows)
    output_df.to_csv(OUTPUT_PATH, index=False)

    print("✅ Smart output generated at:", OUTPUT_PATH)


# -------------------------------
if __name__ == "__main__":
    main()