import re
import streamlit as st

st.set_page_config(
    page_title="MTG Deck Fixer",
    page_icon="🧙",
    layout="centered"
)

st.title("🧙 MTG Deck Fixer")
st.write("Paste your decklist below. Sideboards will be removed, split cards fixed, and F / E cleaned.")

def fix_mtg_deck(deck_text: str) -> str:
    lines = deck_text.splitlines()
    fixed_lines = []

    for line in lines:
        # Stop at SIDEBOARD
        if line.strip().upper().startswith("SIDEBOARD"):
            break

        # Remove F and E
        line = re.sub(r"\s*(F|E)*\s", " ", line)

        # Fix split cards: " / " → " // "
        line = re.sub(r"(?<!/)\s/\s(?!/)", " // ", line)

        # Normalize spaces
        line = re.sub(r"\s+", " ", line).rstrip()

        if line.strip():
            fixed_lines.append(line)

    return "\n".join(fixed_lines)


deck_input = st.text_area(
    "Paste your MTG decklist here:",
    height=300,
    placeholder="Paste your decklist here..."
)

if st.button("Fix deck"):
    if deck_input.strip():
        fixed_deck = fix_mtg_deck(deck_input)

        st.success("Deck fixed!")

        st.code(fixed_deck, language="text")
    else:
        st.warning("Please paste a decklist first.")