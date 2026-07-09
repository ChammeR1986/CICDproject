def is_palindrome(text: str) -> bool:

    ready_text = text.lower().strip()

    if not ready_text or not ready_text.isalpha():
        return False

    return ready_text == ready_text[::-1]


