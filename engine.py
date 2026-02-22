import re
import pdfplumber

class DocumentProcessor:
    """Handles the geometric and regex-based decomposition of documents."""
    
    @staticmethod
    def strip_chrome(page: pdfplumber.page.Page, patterns: list) -> pdfplumber.page.Page:
        """Removes footers/headers based on provided regex patterns."""
        lines = page.extract_text_lines()
        footer_y = None
        
        # Combine patterns into a single regex for efficiency
        combined_regex = re.compile("|".join(patterns), re.IGNORECASE)
        
        for line in lines:
            if combined_regex.search(line["text"]):
                if footer_y is None or line["top"] < footer_y:
                    footer_y = line["top"]
        
        if footer_y:
            # We crop 1 unit above the match to ensure the line is gone
            return page.crop((0, 0, page.width, footer_y - 1))
        return page

    @staticmethod
    def split_by_keyword(text: str, pattern: str) -> list[str]:
        """Recursive splitting that preserves delimiters."""
        # Using capture groups in re.split keeps the delimiter in the result
        parts = re.split(f"({pattern})", text)
        if len(parts) <= 1:
            return parts
        
        # Merge the delimiter (even index) with the content (odd index)
        return [parts[i] + parts[i+1] for i in range(1, len(parts), 2)]