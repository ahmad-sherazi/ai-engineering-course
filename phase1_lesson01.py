from app.core.log_setup import setup_logging
from app.llm.gemini_client import ask, summarize

def main():
    setup_logging()

    print("--- 1. Seedha sawal ---")
    print(ask("RAG ko ek line mein asaan Urdu mein samjhao."))

    print("--- 2. System instruction ---")
    print(ask(
        "Mujhe Python seekhni hai, kahan se shuru karun?",
        system="Tum ek pirate ho. Sirf pirate ki tarah jawab do.",
    ))

    print("--- 3. Temperature 0 (do baar) ---")
    for _ in range(2):
        print(ask("Pakistan ka dar-ul-hukumat kaun sa hai? Ek lafz mein.", temperature=0.0))

    print("--- 4. Temperature 2 (do baar) ---")
    for _ in range(2):
        print(ask("Ek anokha naam batao ek chhoti si dukaan ka.", temperature=2.0))

    print("--- 5. Summarize ---")
    print(summarize("AI Engineer Course mein aapko AI ke mukhtalif pehlu seekhne ko milenge, jaise ke RAG, Agents, aur MCP. Yeh course aapko AI ki duniya mein ek mazboot buniyad dega."))

    print("--- 6. Memory test ---")
    print(ask("Mera naam Ahmad hai."))
    print(ask("Mera naam kya hai?"))

if __name__ == "__main__":
    main()