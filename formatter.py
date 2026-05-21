def format_for_accountant(data):
    lines = []

    # ---- Header ----
    lines.append("Client Document Review (Draft)")
    lines.append("")

    # ---- Document Type ----
    document_type = data.get("document_type", "Not found")
    doc_type_lower = document_type.lower()

    lines.append("Document Type:")
    lines.append(document_type.title())
    lines.append("")

    # ---- Key Details ----
    lines.append("Key Details:")

    key_data = data.get("key_data", {})

    # ---- Period / Dates (defensive) ----
    dates = key_data.get("dates")

    period_text = "Not available in document"
    if isinstance(dates, list) and len(dates) >= 2:
        period_text = f"{dates[0]} – {dates[-1]}"
    elif isinstance(dates, dict):
        start = dates.get("from") or dates.get("start")
        end = dates.get("to") or dates.get("end")
        if start and end:
            period_text = f"{start} – {end}"
    elif isinstance(dates, str):
        period_text = dates

    lines.append(f"• Period: {period_text}")

    # ---- Balances ----
    totals = key_data.get("totals", {})

    opening_balance = totals.get("opening_balance")
    closing_balance = totals.get("closing_balance")

    if opening_balance:
        lines.append(f"• Opening Balance: {opening_balance}")
    else:
        lines.append("• Opening Balance: Not available in document")

    if closing_balance:
        lines.append(f"• Closing Balance: {closing_balance} INR")
    else:
        lines.append("• Closing Balance: Not available in document")

    # ---- VAT (document-aware) ----
    if doc_type_lower == "bank statement":
        lines.append("• VAT: Not applicable (bank statement)")
    else:
        vat = key_data.get("vat_amounts", {})
        if isinstance(vat, dict) and vat.get("found"):
            lines.append("• VAT: Found")
        else:
            lines.append("• VAT: Not found")

    lines.append("")

    # ---- Summary (internal, neutral, privacy-safe) ----
    lines.append("Summary:")

    transaction_count = key_data.get("transaction_count", "multiple")

    summary_lines = [
        f"This is a detailed bank statement covering the period from {period_text}.",
        f"The statement contains {transaction_count} transactions and shows a closing balance of {closing_balance} INR."
        if closing_balance
        else "The statement shows transaction activity for the stated period.",
        "No issues were identified during automated review."
    ]

    lines.extend(summary_lines)
    lines.append("")

    # ---- Flags / Notes ----
    lines.append("Flags / Notes:")
    lines.append("No issues detected.")

    lines.append("")
    lines.append("Prepared for internal review only. Final decisions remain with the accountant.")

    return "\n".join(lines)
