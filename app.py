#!/usr/bin/env python3
"""Simple CLI demo script.

Usage examples:
  python app.py --name Alice --count 3
  python app.py --version
"""

import argparse

VERSION = "0.1.0"


def greet(name: str, count: int) -> None:
	for _ in range(count):
		print(f"Hello, {name}!")


def main() -> None:
	parser = argparse.ArgumentParser(description="Simple CLI demo")
	parser.add_argument("--name", "-n", default="World", help="Name to greet")
	parser.add_argument("--count", "-c", type=int, default=1, help="How many times to print greeting")
	parser.add_argument("--version", action="store_true", help="Show version and exit")
	args = parser.parse_args()
	if args.version:
		print(VERSION)
		return
	greet(args.name, args.count)


if __name__ == "__main__":
	main()


