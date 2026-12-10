import json

from app.core.log_setup import setup_logging
from app.llm.gemini_client import ask, ask_structured
from app.schemas.analysis import ReviewAnalysis, ExpenseReport

REVIEW = "Wah! Parcel 10 din baad aaya, kamaal ki service hai."

EXPENSE_TEXT = (
    "Is mahine kiraya 15000 diya, bijli ka bill 8500 aaya, "
    "aur ration par 18000 lage. School fees 6000 thi."
)


def level1_fragile() -> None:
    prompt = (
        'Is review ka sentiment batao. Sirf JSON do, is shakal mein: '
        '{"sentiment": "...", "reason": "..."}\n'
        f"Review: {REVIEW}"
    )
    raw = ask(prompt, temperature=0.0)
    print("Raw jawab:", repr(raw))
    try:
        print("Parse hua:", json.loads(raw))
    except (json.JSONDecodeError, TypeError) as e:
        print("Parse FAIL:", e)


def level3_schema() -> None:
    prompt = f"Is review ka sentiment batao.\n<review>\n{REVIEW}\n</review>"
    result = ask_structured(prompt, ReviewAnalysis)
    if result is None:
        print("Jawab nahi mila")
        return
    print("Object:", result)
    print("Sentiment:", result.sentiment.value)
    print("Wajah:", result.reason)
    print("Dict:", result.model_dump())


def extract_expenses() -> None:
    prompt = f"Neeche ke text se kharche nikalo.\n<text>\n{EXPENSE_TEXT}\n</text>"
    report = ask_structured(prompt, ExpenseReport)
    if report is None:
        print("Jawab nahi mila")
        return
    for item in report.items:
        print(f"  {item.name}: {item.amount}")
    total = sum(item.amount for item in report.items)
    print("Total (code ne jama kiya):", total)


def main() -> None:
    setup_logging()
    print("=== 1. Darja 1: sirf prompt (kamzor) ===")
    level1_fragile()
    print("\n=== 2. Darja 3: schema + Pydantic ===")
    level3_schema()
    print("\n=== 3. Text se kharche nikalna ===")
    extract_expenses()


if __name__ == "__main__":
    main()