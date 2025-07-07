import re
from typing import Dict, Optional

def find_document_number(text: Optional[str], DOCUMENT_PATTERNS) -> Optional[Dict[str, str]]:
    """Busca números de documento en el texto usando múltiples patrones y validaciones."""


    for doc_type, config in DOCUMENT_PATTERNS.items():
        for pattern in config['patterns']:
            matches = re.finditer(pattern, text, re.IGNORECASE)
            for match in matches:
                number = match.group(1)
                if number and config['validation'](number):
                    return {
                            'type': doc_type,
                            'number': number,
                            'full_match': match.group(0)
                            }
    return None
