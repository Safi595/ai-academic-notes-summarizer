
import re
from collections import Counter
import streamlit as st

STOP_WORDS = {
    "the", "and", "for", "that", "this", "with", "are", "from", "was",
    "were", "have", "has", "had", "not", "but", "you", "your", "can",
    "will", "into", "about", "their", "there", "been", "also", "more",
}

st.set_page_config(page_title="AI Academic Notes Summarizer")
st.title("AI Powered Academic Notes Summarizer")

notes = st.text_area("Apne lecture notes yahan paste karein:", height=200)
num_sentences = st.slider("Summary mein kitni lines chahiye?", 1, 5, 3)

if st.button("Summarize"):
    if not notes.strip():
        st.warning("Pehle kuch notes paste karein.")
    else:
        words = [
            w for w in re.findall(r"[a-zA-Z]{3,}", notes.lower())
            if w not in STOP_WORDS
        ]
        freq = Counter(words)
        sentences = [
            s.strip() for s in re.split(r"(?<=[.!?])\s+", notes.strip()) if s.strip()
        ]
        scored = sorted(
            sentences,
            key=lambda s: sum(freq[w] for w in re.findall(r"[a-zA-Z]{3,}", s.lower())),
            reverse=True,
        )
        st.subheader("Summary")
        for line in scored[:num_sentences]:
            st.write("- " + line)

        st.subheader("Top Key Terms")
        st.write(", ".join(word for word, _ in freq.most_common(8)))
