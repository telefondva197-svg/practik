import json
from dataclasses import asdict
from typing import List
from models import Transaction
def export_to_json(transactions: List[Transaction], filepath: str) -> None:
    data = [asdict(tx) for tx in transactions]
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

        
# TODO: Реализуйте export_to_csv(transactions: List[Transaction], filepath: str) -> None