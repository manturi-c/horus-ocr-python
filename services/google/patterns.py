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
}
