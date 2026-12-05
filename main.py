from pathlib import Path
from datetime import datetime
from src.sentinel.analyzer import SafetyAnalyzer
from src.sentinel.reporter import save_reports

def main():
    print("\n=== SENTINEL | AI SAFETY AUTOMATION ===")
    print("Enter text to review. Type 'exit' to quit.\n")
    analyzer = SafetyAnalyzer()
    while True:
        try:
            text = input("Text to review: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nExiting Sentinel.")
            break
        if text.lower() in {"exit", "quit"}:
            print("Exiting Sentinel.")
            break
        if not text:
            print("Please enter some text.\n")
            continue
        result = analyzer.analyze(text)
        print(f"\nRisk level : {result.risk_level}")
        print(f"Risk score : {result.risk_score}/100")
        print(f"Action     : {result.recommended_action}")
        print("Signals    : " + (", ".join(result.signals) if result.signals else "none"))
        stamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
        json_path, md_path = save_reports(result, Path("reports"), stamp)
        print(f"JSON report: {json_path}")
        print(f"MD report  : {md_path}\n")

if __name__ == "__main__":
    main()
