import regex as re

# GPT-2 style pre-tokenization pattern (Jurafsky & Martin, Ch. 2.6.9)
# Uses third-party `regex` because built-in `re` lacks Unicode \p{L} and \p{N} classes.
GPT2_SPLIT_PATTERN = re.compile(
    r"""'s|'t|'re|'ve|'m|'ll|'d| ?\p{L}+| ?\p{N}+| ?[^\s\p{L}\p{N}]+|\s+(?!\S)|\s+"""
)


def pretokenize(text: str) -> list[str]:
    """Split raw text into word/punctuation/number chunks before BPE merges."""
    if not text:
        return []
    return GPT2_SPLIT_PATTERN.findall(text)


if __name__ == "__main__":
    sample = "We're testing 350 tokens! नमस्ते दुनिया?"
    print(pretokenize(sample))