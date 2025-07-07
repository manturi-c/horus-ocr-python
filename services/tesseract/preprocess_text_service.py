import re
def preprocess_text(text: str) -> str:
    """Enhanced preprocessing for medical OCR"""
    if not text:
        return ""

    # First pass: Fix common medical term corruptions
    medical_corrections = {
        r'H[1I]57[0O]R1[4A] C1[1I]N1C[4A]': 'HISTORIA CLINICA',
        r'N°? H[1I][5S][T7][0O]R1[4A]': 'N° HISTORIA CLINICA',
        r'MC06N71F1C4C1Ó': 'IDENTIFICACIÓN',
        r'[0O]F7[4A]1M[6G]': 'OFTALMOLÓGICA'
    }

    for pattern, correction in medical_corrections.items():
        text = re.sub(pattern, correction, text, flags=re.IGNORECASE)

    # Preserve line breaks but clean them
    text = re.sub(r'\n+', '\n', text)  # Multiple newlines to single
    text = re.sub(r'[^\S\n]+', ' ', text)  # Multiple spaces to single, keep newlines

    # Gentle character corrections (only for digits)
    digit_corrections = {
        'O': '0', 'o': '0', 'l': '1', 'I': '1',
        'S': '5', 'Z': '2', 'T': '7'
    }
    for wrong, right in digit_corrections.items():
        text = re.sub(rf'(?<=\d){wrong}(?=\d)', right, text)  # Only between digits

    return text
