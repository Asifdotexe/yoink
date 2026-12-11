import json
import os
import subprocess
import sys
from pathlib import Path

from yoink.core.shield import generate_pseudonym

# Windows terminals often default to cp1252, which cannot render box-drawing or emoji characters.
if os.name == "nt":
    subprocess.run(["cmd", "/c", ""], check=False)
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")

RESET, BOLD, DIM = "\033[0m", "\033[1m", "\033[2m"
CYAN, GREEN, YELLOW, RED = "\033[36m", "\033[32m", "\033[33m", "\033[31m"
HIDE_CURSOR, SHOW_CURSOR, CLEAR_LINE, MOVE_UP = "\033[?25l", "\033[?25h", "\033[2K", "\033[{}A"


def _is_real_tty() -> bool:
    try:
        return hasattr(sys.stdin, "fileno") and os.isatty(sys.stdin.fileno())
    except (OSError, ValueError, AttributeError):
        return False


def _read_key() -> str:
    """Read a single keypress without echo, returning 'up', 'down', 'enter', 'q', or literal char."""
    if os.name == "nt":
        import msvcrt

        key = msvcrt.getwch()
        if key in ("\r", "\n"):
            return "enter"
        if key == "\x1b":
            return "q"
        if key in ("\x00", "\xe0"):
            # Windows arrow keys emit a two-character scan code sequence.
            return {"H": "up", "P": "down"}.get(msvcrt.getwch(), "")
        return key

    import termios
    import tty

    fd = sys.stdin.fileno()
    old_settings = termios.tcgetattr(fd)
    try:
        tty.setraw(fd)
        key = sys.stdin.read(1)
        if key in ("\r", "\n"):
            return "enter"
        if key == "\x1b":
            if sys.stdin.read(1) == "[":
                return {"A": "up", "B": "down"}.get(sys.stdin.read(1), "q")
            return "q"
        return key
    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)


def _select_menu(items: list[str], title: str, allow_cancel: bool = False) -> int:
    """
    Render an arrow-key menu in a real TTY or fall back to numbered input() in tests/pipes.

    :param options: List of (icon, label) tuples.
    :param title: Header text above the menu.
    :return: Index of the selected option.
    """
    if not _is_real_tty():
        start_index = 1 if allow_cancel else 0
        print(f"  {BOLD}{title}{RESET}\n")
        for idx, label in enumerate(items, start_index):
            print(f"    {BOLD}{CYAN}{idx}{RESET} {DIM}|{RESET} {label}")
        prompt = "  Select # to remove (Enter to cancel): " if allow_cancel else "  Select option: "
        try:
            raw_choice = input(f"\n{DIM}{prompt}{RESET}").strip()
        except (KeyboardInterrupt, EOFError):
            return -1 if allow_cancel else len(items) - 1
        if allow_cancel and not raw_choice:
            return -1
        try:
            parsed = int(raw_choice) - start_index
            return parsed if 0 <= parsed < len(items) else -1
        except ValueError:
            return -1

    display_items = items + (["Cancel"] if allow_cancel else [])
    cursor = 0
    total = len(display_items)

    def _render() -> list[str]:
        rows = [
            f"  {CYAN}{BOLD}> {label}{RESET}" if idx == cursor else f"    {DIM}{label}{RESET}"
            for idx, label in enumerate(display_items)
        ]
        return [f"  {BOLD}{title}{RESET}", "", *rows, "", f"  {DIM}up/down navigate  enter select  q quit{RESET}"]

    def _clear_menu(line_count: int) -> None:
        sys.stdout.write(MOVE_UP.format(line_count) + (CLEAR_LINE + "\n") * line_count + MOVE_UP.format(line_count) + SHOW_CURSOR)
        sys.stdout.flush()

    sys.stdout.write(HIDE_CURSOR + "\n".join(rendered := _render()) + "\n")
    sys.stdout.flush()

    try:
        while True:
            key = _read_key()
            if key == "up":
                cursor = (cursor - 1) % total
            elif key == "down":
                cursor = (cursor + 1) % total
            elif key in ("enter", "q"):
                _clear_menu(len(rendered))
                if key == "q" or (allow_cancel and cursor == len(items)):
                    return -1 if allow_cancel else len(items) - 1
                return cursor
            else:
                continue
            sys.stdout.write(MOVE_UP.format(len(rendered)))
            rendered = _render()
            sys.stdout.write("".join(f"{CLEAR_LINE}\r{line}\n" for line in rendered))
            sys.stdout.flush()
    except (KeyboardInterrupt, EOFError):
        sys.stdout.write(SHOW_CURSOR)
        sys.stdout.flush()
        return -1 if allow_cancel else len(items) - 1


def _format_replacement(value: str, is_domain: bool, pseudonym_masking: bool) -> str:
    if not pseudonym_masking:
        return "[REDACTED_DOMAIN]" if is_domain else "[REDACTED]"
    pseudonym = generate_pseudonym(value)
    return f"{pseudonym.lower()}.local" if is_domain else pseudonym


def _load_json_dict(config_path: Path) -> dict:
    if not config_path.exists():
        return {}
    try:
        return json.loads(config_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"  {YELLOW}Warning: Could not load {config_path}: {exc}{RESET}")
        return {}


def save_config(config_path: Path, config: dict) -> bool:
    """Merge censor fields into existing config_path so unrelated settings are preserved."""
    try:
        merged = _load_json_dict(config_path)
        for key in ("censor_words", "censor_domains", "pseudonym_masking"):
            merged[key] = config[key]
        config_path.write_text(json.dumps(merged, indent=2), encoding="utf-8")
        return True
    except (OSError, KeyError, TypeError) as exc:
        print(f"\n  {RED}Auto-save failed: {exc}{RESET}\n")
        return False


def print_header() -> None:
    """Print the censor wizard banner."""
    print(f"\n  {BOLD}{CYAN}YOINK CENSOR WIZARD{RESET} {DIM}- Active Masking & Shielding Configuration{RESET}\n")


def print_status(config: dict, heading: str = "Status") -> None:
    """Display active censor words, domains, and pseudonym mode."""
    words = config.get("censor_words", [])
    domains = config.get("censor_domains", [])
    pseudo = config.get("pseudonym_masking", True)
    badge = f"{GREEN}[Pseudonym]{RESET}" if pseudo else f"{YELLOW}[Redacted]{RESET}"
    print(f"  {BOLD}{heading}{RESET}  {badge}\n")

    for label, entries, is_domain in (("Censored Words", words, False), ("Censored Domains", domains, True)):
        if not entries:
            print(f"  {BOLD}{label}{RESET}  {DIM}(none){RESET}\n")
            continue
        print(f"  {BOLD}{label}{RESET} {DIM}({len(entries)}){RESET}")
        for entry in entries:
            print(f"    * {entry} -> {GREEN}{_format_replacement(entry, is_domain, pseudo)}{RESET}")
        print()


def _add_entries(config_path: Path, config: dict, key: str, title: str, prompt_hint: str, is_domain: bool) -> None:
    print(f"\n  {BOLD}{CYAN}-- {title} --{RESET}\n  {prompt_hint}")
    raw_input = input(f"  {DIM}Comma-separated:{RESET} ").strip()
    if not raw_input:
        print(f"\n  {YELLOW}No input provided.{RESET}\n")
        return

    added_count = 0
    for item in (part.strip() for part in raw_input.split(",") if part.strip()):
        if item not in config[key]:
            config[key].append(item)
            added_count += 1
            preview = _format_replacement(item, is_domain, config["pseudonym_masking"])
            if is_domain and config["pseudonym_masking"]:
                preview = f"*.{preview}"
            print(f"    + {item} -> {GREEN}{preview}{RESET}")

    if added_count and save_config(config_path, config):
        print(f"\n  {GREEN}Added {added_count} item(s) - auto-saved.{RESET}\n")
    elif not added_count:
        print(f"\n  {YELLOW}All entries already exist in the list.{RESET}\n")


def run_censor_tui(config_path: Path, target_path: Path) -> None:
    """Run the interactive censor configuration dashboard."""
    config = _load_json_dict(config_path)
    for key, default in (("censor_words", []), ("censor_domains", []), ("pseudonym_masking", True)):
        config.setdefault(key, default)

    menu_items = ["Add words to censor", "Add domains to censor", "Remove a word or domain", "Toggle pseudonym masking", "Save & exit"]
    while True:
        print_header()
        print_status(config)
        selected = _select_menu(menu_items, "Actions")

        if selected == 0:
            _add_entries(config_path, config, "censor_words", "Add Words", "Enter project or company names to censor.", False)
        elif selected == 1:
            _add_entries(config_path, config, "censor_domains", "Add Domains", "Enter internal domain roots (e.g. internal.net).", True)
        elif selected == 2:
            entries = [("censor_words", "WORD", w) for w in config["censor_words"]] + [("censor_domains", "DOMAIN", d) for d in config["censor_domains"]]
            if not entries:
                print(f"\n  {YELLOW}No active words or domains to remove.{RESET}\n")
                continue
            remove_idx = _select_menu([f"[{tag}] {name}" for _, tag, name in entries], "Select entry to remove", allow_cancel=True)
            if remove_idx >= 0:
                key, tag, name = entries[remove_idx]
                config[key].remove(name)
                if save_config(config_path, config):
                    print(f"\n  {GREEN}Removed {tag.lower()} '{name}' - auto-saved.{RESET}\n")
        elif selected == 3:
            config["pseudonym_masking"] = not config["pseudonym_masking"]
            if save_config(config_path, config):
                print(f"\n  {GREEN}Pseudonym masking {'ENABLED' if config['pseudonym_masking'] else 'DISABLED'}.{RESET}\n")
        elif selected == 4:
            print(f"\n  {DIM}Goodbye!{RESET}\n")
            sys.exit(0)
        else:
            print(f"\n  {RED}Invalid option.{RESET}\n")


def _prompt_lines(title: str, description: str, item_label: str) -> list[str]:
    print(f"\n  {BOLD}{CYAN}-- {title} --{RESET}\n  {description}\n  {DIM}Enter one per line. Empty line to continue.{RESET}\n")
    collected: list[str] = []
    while (value := input(f"  {DIM}{item_label} {len(collected) + 1}:{RESET} ").strip()):
        if value not in collected:
            collected.append(value)
    return collected


def run_censor_init(config_path: Path) -> None:
    """Interactively initialize censor rules and merge them into config_path."""
    print_header()
    try:
        censor_words = _prompt_lines("Step 1 - Censor Words", "Proprietary names, internal projects, company names.", "Word")
        censor_domains = _prompt_lines("Step 2 - Censor Domains", "Internal domain roots (e.g. internal.net).", "Domain")
        pseudonym_masking = input(f"\n  {DIM}Enable Pseudonym Masking? (Y/n):{RESET} ").strip().lower() not in ("n", "no", "false")
        config = _load_json_dict(config_path)
        config.update({"censor_words": censor_words, "censor_domains": censor_domains, "pseudonym_masking": pseudonym_masking})
        config_path.write_text(json.dumps(config, indent=2), encoding="utf-8")
        print(f"\n  {GREEN}Configuration saved to {config_path}{RESET} (Words: {len(censor_words)}, Domains: {len(censor_domains)})\n")
    except (KeyboardInterrupt, EOFError):
        print(f"\n  {YELLOW}Initialization aborted.{RESET}\n")
        sys.exit(1)


def run_censor_show(config_path: Path) -> None:
    """Display active censor mappings from config_path."""
    if not config_path.exists():
        print(f"\n  {RED}Configuration file not found at {config_path}.{RESET}\n")
        sys.exit(1)
    try:
        config = json.loads(config_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"\n  {RED}Error loading configuration: {exc}{RESET}\n")
        sys.exit(1)
    print_header()
    print_status(config, heading="Active Masking Rules & Mappings")
