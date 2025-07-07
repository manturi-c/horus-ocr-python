DOCUMENT_PATTERNS = {
    'CC': {
        'patterns': [
            r'N[°º]\s*HISTORIA\s+CLINICA\s*[\n\s]*([0-9]{4,})',
            r'\b(?:ID|1D:|CC|1D|ICC|Identificaci[oóé]n\s*CC)\s*[:]?\s*(\d{4,})\b',
            r'N[°º]\s*RECORD\s+CLINICA.*?(\d+)',
            r'C[ée]dula\s+de\s+Ciudadan[ií]a\s*[:]?\s*(\d+)'
            r'N[°º][\s_]+HISTORIA[\s_]+CLINICA[\s_:=\-]*\n[\s\d]*(\d{5,})'
            r'N[°º][\s_]+HISTORIA[\s_]+CLINICA[\s_:=-]*.*?(\d{5,})'
        ],
        'validation': lambda x: len(x) >= 6
    },
    'CC': {
        'patterns': [
            # More flexible patterns for medical records
            # r'(?:HISTORIA CL[IÍ]NICA|RECORD (?:DE )?ANESTESIA|N[°º] RECORD)\s*[:=\-\s]*\n?\s*(\d{4,})',
            r'(?:ID|)\s*[:]?\s*(\d{4,})',
            # r'N[°º]\s*(?:H\.?C\.?|Record)\s*[:]?\s*(\d+)',
            # More general patterns that might appear in medical forms
            r'IDENTIFICACI[OÓ]N.*?\n.*?(\d{6,})\b',
            r'PACIENTE.*?\n.*?(\d{6,})'
            ],
        'validation': lambda x: len(x) >= 4  # Medical records might have shorter IDs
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
        }
}
