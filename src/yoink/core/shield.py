import hashlib
import re
from functools import cache

DEFAULT_PATTERNS = {
    "ip_address": r"\b(?:(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.){3}(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\b",
    "email": r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b",
    "private_key": r"-----BEGIN[ A-Z0-9_-]+PRIVATE KEY-----[^-]+-----END[ A-Z0-9_-]+PRIVATE KEY-----",
    "aws_access_key": r"\b(AKIA|ASCA|ASIA)[0-9A-Z]{16}\b",
    "generic_api_key": r"\b(key|api|secret|token|password|passwd|auth)_?(key|api|secret|token|password|passwd|auth)?\s*[:=]\s*['\"]([a-zA-Z0-9_\-]{16,})['\"]",
}

# We pre-compile default regex patterns at the module level to avoid the
# CPU overhead of compiling patterns repeatedly on every scanned file.
_COMPILED_DEFAULT_PATTERNS = {
    label: re.compile(pattern, re.IGNORECASE | (re.MULTILINE | re.DOTALL if label == "private_key" else 0),)
    for label, pattern in DEFAULT_PATTERNS.items()
}

PHONETIC_ALPHABET = [
    "Americano", "Big", "Cheeks", "Dee", "Echo", "Fang", "Golf", "Hydro",
    "Icono", "Jay", "Koala", "Llama", "Missy", "Neutron", "Oscar", "Pastry",
    "Queen", "Romeo", "Sleepy", "Trees", "Unit", "Vegan", "West", "Xray",
    "Yoink", "Zerche",
]


# Combine default patterns into a single-pass regex so each file is scanned once instead of five times.
_COMBINED_DEFAULT_RE = re.compile(
    "|".join(
        [
            rf"(?P<ip_address>{DEFAULT_PATTERNS['ip_address']})",
            rf"(?P<email>{DEFAULT_PATTERNS['email']})",
            rf"(?P<private_key>{DEFAULT_PATTERNS['private_key']})",
            rf"(?P<aws_access_key>{DEFAULT_PATTERNS['aws_access_key']})",
            r"(?P<generic_api_key>\b(?:key|api|secret|token|password|passwd|auth)_?(?:key|api|secret|token|password|passwd|auth)?\s*[:=]\s*['\"](?P<generic_secret>[a-zA-Z0-9_\-]{16,})['\"])",
        ]
    ),
    re.IGNORECASE,
)
_AWS_KEY_RE = re.compile(DEFAULT_PATTERNS["aws_access_key"], re.IGNORECASE)


def _replace_default_secret(match: re.Match[str]) -> str:
    """
    Dispatch replacement formatting for the single-pass default secret regex.

    :param match: Regex match from _COMBINED_DEFAULT_RE.
    :return: Masked replacement string preserving surrounding key syntax when applicable.
    """
    group = match.lastgroup
    if group == "generic_api_key" or group == "generic_secret":
        secret_value = match.group("generic_secret")
        if _AWS_KEY_RE.fullmatch(secret_value):
            return match.group(0).replace(secret_value, "<AWS_ACCESS_KEY>")
        return match.group(0).replace(secret_value, "<GENERIC_API_KEY>")
    if group == "private_key":
        return "-----BEGIN PRIVATE KEY-----\n<PRIVATE_KEY>\n-----END PRIVATE KEY-----"
    return f"<{group.upper()}>"


def mask_secrets(content: str, custom_patterns: dict[str, str] | None = None) -> str:
    """Mask built-in and custom secret patterns while ignoring malformed user regexes.

    :param content: Raw text content of the file.
    :param custom_patterns: Dictionary mapping custom labels to regex strings.
    :return: Sanitized content with sensitive information masked.
    """
    if not custom_patterns:
        return _COMBINED_DEFAULT_RE.sub(_replace_default_secret, content)

    patterns = dict(_COMPILED_DEFAULT_PATTERNS)
    for label, pattern_str in custom_patterns.items():
        try:
            flags = re.IGNORECASE | (re.MULTILINE | re.DOTALL if "private_key" in label else 0)
            patterns[label] = re.compile(pattern_str, flags)
        except re.error:
            pass

    masked_content = content
    for label, regex in patterns.items():
        tag = f"<{label.upper()}>"
        if label == "generic_api_key":
            # Replace only the captured secret value (group 3) so the surrounding key assignment stays readable.
            masked_content = regex.sub(lambda m, replacement_tag=tag: m.group(0).replace(m.group(3), replacement_tag), masked_content)
        elif label == "private_key":
            masked_content = regex.sub(
                f"-----BEGIN PRIVATE KEY-----\n{tag}\n-----END PRIVATE KEY-----",
                masked_content,
            )
        else:
            masked_content = regex.sub(tag, masked_content)
    return masked_content


def strip_compliance(content: str, compliance_patterns: dict[str, str] | None = None) -> str:
    """Replace user-defined compliance regexes with their configured labels.

    :param content: Raw text content of the file.
    :param compliance_patterns: Mapping of regex target pattern to replacement.
    :return: Cleaned text content.
    """
    for target_pattern, replacement_label in (compliance_patterns or {}).items():
        try:
            content = re.sub(target_pattern, replacement_label, content, flags=re.IGNORECASE)
        except re.error:
            pass
    return content


@cache
def generate_pseudonym(word: str) -> str:
    """
    Return a deterministic CamelCase phonetic pseudonym (e.g. 'Alpha1') for a term.

    :param word: The raw word string to obfuscate.
    :return: A CamelCase pseudonym string (e.g. "Alpha1").
    """
    normalized = word.lower().strip()
    if not normalized:
        return "Codenamed0"
    digest = hashlib.sha256(normalized.encode("utf-8")).digest()
    phonetic_word = PHONETIC_ALPHABET[int.from_bytes(digest[:4], "big") % len(PHONETIC_ALPHABET)]
    number = (int.from_bytes(digest[4:8], "big") % 99) + 1
    return f"{phonetic_word}{number}"


@cache
def _compile_censor_regex(word: str) -> re.Pattern[str]:
    """
    Compile and cache a case-insensitive regex for a censored word.

    :param word: Censored word string to match.
    :return: Compiled regex pattern.
    """
    return re.compile(re.escape(word), re.IGNORECASE)


@cache
def _compile_domain_regex(domain: str) -> re.Pattern[str]:
    """
    Compile and cache a subdomain-aware regex for a censored domain.

    :param domain: Censored domain root to match.
    :return: Compiled regex pattern.
    """
    return re.compile(r"\b([a-zA-Z0-9.-]+\.)?" + re.escape(domain) + r"(?![a-zA-Z0-9.-])", re.IGNORECASE)


def censor_content(
    content: str,
    censor_words: list[str] | None = None,
    censor_domains: list[str] | None = None,
    pseudonym_masking: bool = True,
) -> str:
    """
    Mask configured words (respecting CamelCase/snake_case boundaries) and domains.

    :param content: Raw text content.
    :param censor_words: List of specific words/identifiers to replace.
    :param censor_domains: List of domain names to replace.
    :param pseudonym_masking: True to use CamelCase pseudonyms; False to use [REDACTED].
    :return: Sanitized content.
    """
    for raw_word in censor_words or []:
        word = raw_word.strip()
        if not word:
            continue
        replacement = generate_pseudonym(word) if pseudonym_masking else "[REDACTED]"

        def _replace_if_boundary(match: re.Match[str], repl: str = replacement, text: str = content) -> str:
            """
            Replace match only when flanked by non-alphanumeric or CamelCase boundaries.

            :param match: Regex match object for the censored term.
            :param repl: Replacement string (pseudonym or [REDACTED]).
            :param text: Full content string being scanned.
            :return: Replacement string if boundary checks pass, otherwise the original match.
            """
            matched_str = match.group(0)
            pre_char = text[match.start() - 1] if match.start() > 0 else None
            post_char = text[match.end()] if match.end() < len(text) else None
            prefix_ok = pre_char is None or not pre_char.isalnum() or (pre_char.islower() and matched_str[0].isupper())
            suffix_ok = post_char is None or not post_char.isalnum() or (matched_str[-1].islower() and post_char.isupper())
            return repl if (prefix_ok and suffix_ok) else matched_str

        content = _compile_censor_regex(word).sub(_replace_if_boundary, content)

    for raw_domain in censor_domains or []:
        domain = raw_domain.strip()
        if not domain:
            continue
        replacement = (
            rf"\g<1>{generate_pseudonym(domain).lower()}.local"
            if pseudonym_masking
            else "[REDACTED_DOMAIN]"
        )
        content = _compile_domain_regex(domain).sub(replacement, content)

    return content
