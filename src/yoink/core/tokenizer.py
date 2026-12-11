import tiktoken

# Pre-cache encoding at import time to avoid repeated C++ registry lookups per file.
_ENCODING = tiktoken.get_encoding("cl100k_base")
_LAST_RESULT: tuple[str, int] | None = None


def record_token_count(text: str, token_count: int) -> None:
    """
    Cache the token count for the most recently packed output string.

    :param text: Final packed Markdown string.
    :param token_count: Pre-computed BPE token count for text.
    """
    global _LAST_RESULT
    _LAST_RESULT = (text, token_count)


def count_tokens(text: str) -> int:
    """
    Count the number of tokens in the given text using BPE tokenization.

    Uses the cl100k_base (GPT-4) vocabulary to calculate approximate token consumption
    for the final LLM prompt payload.

    :param text: The text content to tokenize and count.
    :return: The total number of tokens in the text.
    """
    if _LAST_RESULT is not None and text is _LAST_RESULT[0]:
        return _LAST_RESULT[1]
    return len(_ENCODING.encode(text, disallowed_special=()))
