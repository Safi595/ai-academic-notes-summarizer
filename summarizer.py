from collections import Counter
import re

STOP_WORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "for", "from", "has",
    "he", "in", "is", "it", "its", "of", "on", "that", "the", "to", "was",
    "were", "will", "with", "this", "these", "those", "or", "can", "into",
    "their", "they", "we", "you", "your", "also", "more", "most", "such",
}

def tokenize(text):
    words = re.findall(r"[a-zA-Z]{3,}", text.lower())
    return [w for w in words if w not in STOP_WORDS]

def split_sentences(text):
    parts = re.split(r"(?<=[.!?])\s+", text.strip())
    return [s.strip() for s in parts if s.strip()]

def summarize_notes(text, num_sentences=3, top_k=5):
    sentences = split_sentences(text)
    tokens = tokenize(text)
    freq = Counter(tokens)

    if not sentences:
        return [], []

    scored = []
    for idx, sentence in enumerate(sentences):
        words = tokenize(sentence)
        score = sum(freq[w] for w in words) / max(len(words), 1)
        scored.append((score, idx, sentence))

    best = sorted(scored, key=lambda item: item[0], reverse=True)[:num_sentences]
    best_in_order = [item[2] for item in sorted(best, key=lambda item: item[1])]
    keywords = [word for word, _ in freq.most_common(top_k)]
    return best_in_order, keywords

def main():
    print("=== AI Powered Academic Notes Summarizer ===")
    print("Paste your lecture notes below. Type END on a new line when done:")

    lines = []
    while True:
        line = input()
        if line.strip().upper() == "END":
            break
        lines.append(line)

    notes = " ".join(lines).strip()
    if not notes:
        print("No notes entered.")
        return

    raw_count = input("How many summary points do you want? (default 3): ").strip()
    num_sentences = int(raw_count) if raw_count.isdigit() and int(raw_count) > 0 else 3

    summary, keywords = summarize_notes(notes, num_sentences=num_sentences)

    print("\n--- Summary ---")
    for i, point in enumerate(summary, start=1):
        print(f"{i}. {point}")

    print("\n--- Key Terms ---")
    print(", ".join(keywords) if keywords else "None")

if __name__ == "__main__":
    main()
