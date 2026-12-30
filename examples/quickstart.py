"""Quickstart: list accounts from a connected Doss account.

Run with DESKLINE_API_KEY set and an end user ID:
    python examples/quickstart.py cons_...
"""

import sys

from deskline_doss import DesklineDossClient


def main() -> None:
    client = DesklineDossClient()
    api = client.for_consumer(sys.argv[1])
    for record in api.iterate_accounts(limit=50):
        print(record["id"])


if __name__ == "__main__":
    main()
