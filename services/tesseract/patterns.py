DOCUMENT_PATTERNS = {
    'CC': {
        'patterns': [
            r'\b(?:ID|1D:|CC|1D|ICC|Identificaci[oóé]n\s*CC)\s*[:]?\s*(\d{5,})\b',
            r'C[ée]dula\s+de\s+Ciudadan[ií]a\s*[:]?\s*(\d+)\b'
        ],
        'validation': lambda x: len(x) >= 6
    },
    'TI': {
        'patterns': [
            r'\bTI\s*[:]?\s*(\d{4,})\b',
            r'Tarjeta\s+de\s+Identidad\s*[:]?\s*(\d+)'
            ],
        'validation': lambda x: len(x) >= 6
        },
    'CE': {
        'patterns': [
            r'\bCE\s*[:]?\s*(\d{4,})\b',
            r'C[ée]dula\s+de\s+Extranjer[ií]a\s*[:]?\s*(\d+)'
            ],
        'validation': lambda x: len(x) >= 6
        },
    'PA': {
        'patterns': [
            r'\bPA\s*[:]?\s*(\d{4,})\b',
            r'Pasaporte\s*[:]?\s*(\d+)'
            ],
        'validation': lambda x: len(x) >= 6
        },
    'NIT': {
        'patterns': [
            r'\bNIT\s*[:]?\s*(\d{4,})\b',
            r'Identificaci[oóé]n\s+Tributaria\s*[:]?\s*(\d+)'
            ],
        'validation': lambda x: len(x) >= 9
        },
}
