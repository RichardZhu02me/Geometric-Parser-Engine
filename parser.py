import re
from typing import Dict, List, Any
from config.fake_config import SPATIAL_CONFIG, DOCUMENT_SECTIONS, EXTRACTION_SCHEMAS

class GeometricParser:
    def __init__(self):
        self.config = EXTRACTION_SCHEMAS
        self.sections = DOCUMENT_SECTIONS

    def extract_fields(self, block_text: str, schema_type: str) -> Dict[str, Any]:
        """
        Uses the config to extract specific fields from a text block.
        Replaces the old manual indexing with dynamic schema mapping.
        """
        results = {}
        schema = self.config.get(schema_type, {})
        
        for field_name, pattern in schema.items():
            match = re.search(pattern, block_text, re.MULTILINE | re.IGNORECASE)
            results[field_name] = match.group(1).strip() if match else None
            
        return results

    def route_blocks(self, blocks: List[str]) -> Dict[str, List[Dict]]:
        """
        Routes text blocks to their respective extraction schemas based on 
        the DOCUMENT_SECTIONS markers.
        """
        final_data = {"assets": [], "entities": [], "unknown": []}

        for block in blocks:
            # Check if this block is an Asset (Vehicle)
            if re.search(self.sections["ASSET_GROUP"], block):
                data = self.extract_fields(block, "asset")
                final_data["assets"].append(data)
            
            # Check if this block is an Entity (Driver)
            elif re.search(self.sections["ENTITY_GROUP"], block):
                data = self.extract_fields(block, "entity")
                final_data["entities"].append(data)
            
            else:
                final_data["unknown"].append(block[:100]) # Log snippet of unknown data

        return final_data

    def handle_inheritance(self, rows: List[List[Any]], common_val: str) -> List[Dict]:
        """
        The 'Deductible Inheritance' logic refactored.
        If a row is missing a value, it inherits the common_val.
        """
        structured_rows = []
        for row in rows:
            # Example logic: if the 'Deductible' column is empty, use common_val
            deductible = row[2] if row[2] else common_val
            structured_rows.append({
                "item": row[0],
                "limit": row[1],
                "deductible": deductible,
                "premium": row[3]
            })
        return structured_rows