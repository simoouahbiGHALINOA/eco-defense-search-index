"""Run a synthetic mission-event ledger example."""

import gc
import os
from tempfile import mkstemp

from . import EcoDefenseSearchIndexStore


def main() -> None:
    descriptor, database = mkstemp(suffix=".sqlite")
    os.close(descriptor)
    try:
        store = EcoDefenseSearchIndexStore(database)
        record = store.append({"kind": "mission-event", "status": "active"})
        print(record)
        print(f"verified={store.verify()}")
    finally:
        gc.collect()
        if os.path.exists(database):
            os.unlink(database)


if __name__ == "__main__":
    main()
