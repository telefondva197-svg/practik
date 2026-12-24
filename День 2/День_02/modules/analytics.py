from typing import List, Dict
from models import Transaction

def expenses_by_category(transactions: List[Transaction]) -> Dict[str, float]:
    summary: Dict[str, float] = {}
    for tx in transactions:
        if tx.tx_type == "expense":
            summary[tx.category] = summary.get(tx.category, 0.0) + tx.amount
            return summary

#=====================================================================================================================
# TODO: Реализуйте calculate_totals(transactions) -> dict с ключами "income", "expense", "balance"

def calculate_totals(transactions) -> dict:
    totals = {"income" : 0.0, "expense" : 0.0, "balance" : 0.0}

    for i in transactions:
        if i.tx_type == "income":
            totals["income"] += i.amount
        elif i.tx_type == "expense":
            totals["expense"] += i.amount

    totals["balance"] = totals["income"] - totals["expense"]
    return totals
#=====================================================================================================================

