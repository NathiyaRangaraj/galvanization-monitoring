"""Anonymized sample: beam ID recognition with PaddleOCR.
Beams are numbered 1-45. Training whole numbers needs much data and
breaks when beam count grows, so digits 0-9 are trained instead:
each digit is boxed separately, OCR-read, then combined (1,2 -> 12).
Client code, weights and images are not included.
"""


def read_beam_id(digit_boxes, ocr):
    """digit_boxes: bounding boxes sorted left-to-right.
    ocr: PaddleOCR-style reader returning a digit per box crop.
    Returns the combined beam ID as int, or None if unreadable.
    """
    digits = []
    for box in sorted(digit_boxes, key=lambda b: b.x_min):
        digit = ocr.read_digit(box.crop)
        if digit is None or not str(digit).isdigit():
            return None  # unreadable -> flag for operator, never guess
        digits.append(str(digit))
    return int("".join(digits)) if digits else None


# Example: beam 12 -> boxes for '1' and '2' -> read_beam_id(...) == 12
# Future beam 46, 57, 123... work the same way, no retraining needed.
