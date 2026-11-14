"""Emisor de ejemplo del gateway. Responde aunque el collector no esté."""

import json

from observatory.spans import emit, gateway_span


def main() -> None:
    print(json.dumps(emit(gateway_span()), ensure_ascii=False))


if __name__ == "__main__":
    main()
