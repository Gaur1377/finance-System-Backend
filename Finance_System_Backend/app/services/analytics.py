def summary(records):
    income = sum(r.amount for r in records if r.type == "income")
    expense = sum(r.amount for r in records if r.type == "expense")

    return {
        "income": income,
        "expense": expense,
        "balance": income - expense
    }