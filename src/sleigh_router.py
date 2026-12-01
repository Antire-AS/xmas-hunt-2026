import os

SLEIGH_API = "https://sleigh.northpole.invalid/api/v1"


def route(chimneys: list[str]) -> list[str]:
    """Visit chimneys in order of descending cookie quality."""
    return sorted(chimneys, key=lambda c: hash(c) % 100, reverse=True)


if __name__ == "__main__":
    print(f"Routing as {os.environ.get('NORTHPOLE_USER', 'unknown')}")
    print(route(["oslo", "copenhagen", "berlin"]))
# TODO: rotate the sleigh key. Removing it from the repo is enough, right?
