"""A tiny self-check runner, so you do not need pytest.

Run it from a week folder:   python check.py
It loads YOUR file drills.py from that folder and runs every check on it.
"""
import importlib.util
import sys
from pathlib import Path


class NotWritten(Exception):
    """Raised when a function or class the check needs is not in your file yet."""


def need(module, name):
    if not hasattr(module, name):
        raise NotWritten(f"write `{name}` in drills.py")
    return getattr(module, name)


def load(folder):
    folder = Path(folder)
    # Only for peeking after you have really tried:  python check.py --solution
    path = folder / ("solutions" if "--solution" in sys.argv else "") / "drills.py"
    if not path.is_file():
        sys.exit(f"Create {path} first. Write it from a blank file, then run this again.")
    spec = importlib.util.spec_from_file_location("drills", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def run(title, checks, folder):
    module = load(folder)
    passed = 0
    print(title)
    for label, check in checks:
        try:
            check(module)
        except NotWritten as error:
            print(f"  not yet  {label}  ({error})")
        except Exception as error:  # a failed assert, or a crash inside your code
            print(f"  FAIL     {label}  ({type(error).__name__}: {error})")
        else:
            print(f"  ok       {label}")
            passed += 1
    print(f"\n{passed} of {len(checks)} passed.")
    if passed == len(checks):
        print("All done. Write one sentence in ../LOG.md about what you finished, then commit.")
    return passed == len(checks)
