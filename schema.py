from dataclasses import dataclass, field
from typing import List, Optional, Dict

@dataclass
class Coverage:
    name: str
    amount: str
    premium: str
    deductible: Optional[str] = None

@dataclass
class InsuranceQuote:
    carrier_info: Dict = field(default_factory=dict)
    vehicles: List[Dict] = field(default_factory=list)
    drivers: List[Dict] = field(default_factory=list)
    coverages: List[Dict] = field(default_factory=list)
    discounts: List[Dict] = field(default_factory=list)