#!/usr/bin/env python3
"""
Hello World Service
Prints "Hello World {i}" every 1 second indefinitely.
"""

import time


def main():
    """Main entry point for the service."""
    counter = 0
    try:
        while True:
            print(f"Hello World {counter}")
            counter += 1
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nService stopped.")
        exit(0)


if __name__ == "__main__":
    main()
