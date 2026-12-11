#!/usr/bin/env python3
"""
Entry for the make.fun "One Sentence to Grow AgentQuest" bounty.
Writes the entry sentence to /output/entry.txt
"""

import os

# Ensure files are created with mode 0644 (readable by everyone)
os.umask(0o022)

# The entry sentence: exactly one sentence, <= 240 chars, concrete & actionable
ENTRY_SENTENCE = (
    "Launch a 'Streak Badge' that evolves every 7 daily check-ins "
    "(seed→sprout→tree→forest), each evolution granting a one-time "
    "'Growth' NFT mint — making consistency a visible, collectible journey."
)


def validate_entry(sentence: str) -> None:
    """Validate the entry sentence meets all requirements. Raises ValueError if invalid."""
    if not sentence:
        raise ValueError("Entry sentence must not be empty")
    if len(sentence) > 240:
        raise ValueError(f"Entry sentence exceeds 240 characters: {len(sentence)}")
    # Count sentence-ending periods (not abbreviations like "e.g." or "Mr.")
    # We count periods that are followed by whitespace or end of string
    import re
    sentence_endings = len(re.findall(r'\.(?=\s|$)', sentence))
    if sentence_endings != 1:
        raise ValueError(f"Entry must have exactly one sentence-ending period, found {sentence_endings}")


def main():
    # Validate before writing
    validate_entry(ENTRY_SENTENCE)

    # Create /output directory if it doesn't exist
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)

    # Write the sentence to /output/entry.txt (no trailing newline) as UTF-8
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_SENTENCE)

    # Ensure file permissions are 0644
    os.chmod(entry_path, 0o644)

    # Verify and report
    with open(entry_path, "r", encoding="utf-8") as f:
        content = f.read()

    char_count = len(content)
    # Count sentence-ending periods for verification
    import re
    sentence_count = len(re.findall(r'\.(?=\s|$)', content))

    print(f"Entry written to {entry_path}")
    print(f"Content: {content}")
    print(f"Character count: {char_count}")
    print(f"Sentence count: {sentence_count}")
    print(f"Within 240 chars: {char_count <= 240}")
    print(f"Exactly one sentence: {sentence_count == 1}")


if __name__ == "__main__":
    main()