class ByteLevelBPE:
    """From-scratch Byte-Level BPE tokenizer (contract stub for Day 1)."""

    def __init__(self) -> None:
        self.merges: dict[tuple[int, int], int] = {}
        self.vocab: dict[int, bytes] = {i: bytes([i]) for i in range(256)}

    def train(self, text: str, vocab_size: int) -> None:
        raise NotImplementedError("Next commit: implement BPE training loop.")

    def encode(self, text: str) -> list[int]:
        raise NotImplementedError("Next commit: implement greedy BPE encoding.")

    def decode(self, ids: list[int]) -> str:
        raw_bytes = b"".join(self.vocab[i] for i in ids)
        return raw_bytes.decode("utf-8", errors="replace")