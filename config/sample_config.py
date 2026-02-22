# fake_config.py
"""
Configuration for the Geometric Parser Engine.
This file contains abstracted regex patterns and geometric settings to demonstrate
framework capability while protecting proprietary insurance schemas.
"""

# Settings for 'Chrome Stripping' (Spatial Pre-processing)
SPATIAL_CONFIG = {
    # Patterns that identify system-generated footers (e.g., Page numbers, Legal IDs)
    "FOOTER_MARKERS": [
        r"Page\s+\d+\s+of\s+\d+",
        r"System\s+Ref\s*:\s*[A-Z0-9]+",
        r"Proprietary\s+and\s+Confidential",
        r"Generated\s+on\s+\d{2}/\d{2}/\d{4}"
    ],
    # Patterns for system headers
    "HEADER_MARKERS": [
        r"INTERNAL\s+USE\s+ONLY",
        r"REVISION\s+DATE\s*:\s*\d{4}"
    ],
    "CROP_PADDING": 2  # Pixels to offset from the detected line to ensure clean cut
}

# The Routing Keys used by the Recursive Splitter
# Instead of hard-coded indices, these markers define the boundaries of logical blocks.
DOCUMENT_SECTIONS = {
    "ASSET_GROUP": r"Asset\s+ID\s*:\s*[A-Z0-9]+",
    "ENTITY_GROUP": r"Individual\s+Profile\s*:\s*\d+",
    "COVERAGE_TABLE_START": r"Summary\s+of\s+Benefits",
}

# Field-level extraction schemas
# These regex patterns are simplified versions of the high-integrity logic 
# used for OAF 1 and Habitational forms.
EXTRACTION_SCHEMAS = {
    "asset": {
        "id_number": r"Serial\s*#\s*:\s*([A-Z0-9]+)",
        "model_year": r"Year\s*:\s*(\d{4})",
        "description": r"Description\s*:\s*(.*?)(?=\n|$)"
    },
    "entity": {
        "full_name": r"Name\s*:\s*([A-Z\s,]+)",
        "experience_level": r"Tenure\s*:\s*(\d+)\s*Years",
        "status": r"Status\s*:\s*(\w+)"
    }
}

# Table Extraction Logic
TABLE_SETTINGS = {
    "HAS_DEDUCTIBLE_INHERITANCE": True,
    "COLUMN_HEADERS": ["Description", "Limit", "Deductible", "Premium"],
    "NULL_VALUES": ["", "N/A", "Inc.", "---"]
}