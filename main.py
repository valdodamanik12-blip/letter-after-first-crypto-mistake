"""Write a short letter to a friend after their first crypto mistake."""

import os
from pathlib import Path

LETTER = """Dear friend,

Thank you for telling me instead of hiding it. I know that sick, quiet feeling — refreshing the screen as if the number might apologize and change. I've sat there too. It doesn't make you foolish; it makes this your first real lesson.

Here's the one I'd keep: never make the second decision while the first still stings. Shame wants a quick trade to erase itself, and that trade is usually just the mistake wearing a rescue costume. Wait until you can calmly say what you'd do, and why.

Close the app tonight. Eat. Sleep. Tomorrow we'll look at what's left together, slowly. You're still the person I trust — just one bruise wiser.

— Me
"""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LETTER, encoding="utf-8")


if __name__ == "__main__":
    main()
