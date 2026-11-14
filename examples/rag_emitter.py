"""Emisor de ejemplo del RAG del RGPD. Responde aunque el collector no esté."""

import json

from observatory.spans import emit, rag_span


def main() -> None:
    print(json.dumps(emit(rag_span()), ensure_ascii=False))


if __name__ == "__main__":
    main()
