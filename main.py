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

def main():
    # Create /output directory if it doesn't exist
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)

    # Write the sentence to /output/entry.txt (no trailing newline)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w") as f:
        f.write(ENTRY_SENTENCE)

    # Ensure file permissions are 0644
    os.chmod(entry_path, 0o644)

    # Verify and report
    with open(entry_path, "r") as f:
        content = f.read()

    char_count = len(content)
    sentence_count = content.count(".")

    print(f"Entry written to {entry_path}")
    print(f"Content: {content}")
    print(f"Character count: {char_count}")
    print(f"Sentence count: {sentence_count}")
    print(f"Within 240 chars: {char_count <= 240}")
    print(f"Exactly one sentence: {sentence_count == 1}")

if __name__ == "__main__":
    main()