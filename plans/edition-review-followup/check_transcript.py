"""Compare the sample terminal session with stdout from the fixed-input sandbox run."""

from pathlib import Path


def main():
    readme = Path("src/javascript-events/README.md").read_bytes()
    marker = b"```text\n$ node timecards.mjs\n"
    if readme.count(marker) != 1:
        raise SystemExit("Expected one example terminal session for timecards.mjs.")
    transcript, closing, _ = readme.split(marker, 1)[1].partition(b"\n```\n")
    if not closing or not transcript.startswith(b"# DEMO ONLY run 1\n"):
        raise SystemExit("The example terminal session is incomplete.")
    result = Path(__file__).parent / "records" / "events.stdout"
    if not result.is_file() or result.read_bytes() != transcript + b"\n":
        raise SystemExit("The README sample differs from the saved sandbox stdout or the capture is missing.")
    print("The sample matches the sandbox stdout byte for byte.")


if __name__ == "__main__":
    main()
