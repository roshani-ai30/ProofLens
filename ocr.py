import logging
import re

from rapidocr import RapidOCR


# Hide RapidOCR INFO messages
logging.getLogger().setLevel(logging.ERROR)

ocr_engine = RapidOCR()


def extract_text(image_path):
    result = ocr_engine(image_path)

    raw_text = ""

    if result.txts:
        raw_text = "\n".join(result.txts)

    amount = ""
    utr = ""
    date = ""
    time = ""
    upi_id = ""
    payment_status = ""

    # Date and Time
    date_time_match = re.search(
        r'Paid on\s+(\d{1,2}\s+\w+\s+\d{4})\s+at\s+(\d{1,2}:\d{2}\s*[AP]M)',
        raw_text,
        re.IGNORECASE
    )

    if date_time_match:
        date = date_time_match.group(1)
        time = date_time_match.group(2)

    # Amount
    amount_match = re.search(
        r'₹\s?[\d,]+(?:\.\d+)?',
        raw_text
    )

    if amount_match:
        amount = amount_match.group()

    # UTR / Transaction ID
    utr_match = re.search(
        r'(?:UTR|Transaction\s*ID|Txn\s*ID)\s*[:\-]?\s*([A-Za-z0-9]+)',
        raw_text,
        re.IGNORECASE
    )

    if utr_match:
        utr = utr_match.group(1)

    # UPI ID
    upi_match = re.search(
        r'[A-Za-z0-9._-]+@[A-Za-z0-9._-]+',
        raw_text
    )

    if upi_match:
        upi_id = upi_match.group()

    # Payment Status
    if re.search(
        r'successful|success|paid',
        raw_text,
        re.IGNORECASE
    ):
        payment_status = "Successful"

    return {
        "amount": amount,
        "utr": utr,
        "date": date,
        "time": time,
        "upi_id": upi_id,
        "payment_status": payment_status,
        "raw_text": raw_text
    }