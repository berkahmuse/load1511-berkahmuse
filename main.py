from pathlib import Path


def build_line() -> str:
    subject = "The temporary rounding fix stayed"
    reason = "dashboards, alerts, and billing now reconcile to its wrong total"
    consequence = "removing it wouldn't restore truth, it would page on-call for finally telling it"
    return f"{subject} because {reason}; {consequence}."


def choose_destination() -> Path:
    preferred = Path("/output/entry.txt")
    try:
        preferred.parent.mkdir(parents=True, exist_ok=True)
        return preferred
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        return fallback


def main() -> None:
    destination = choose_destination()
    destination.write_text(build_line() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
