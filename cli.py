#!/usr/bin/env python3
import argparse
def main():
    p = argparse.ArgumentParser(description="Demo CLI fabrique")
    p.add_argument("--name", default="WORLD", help="Nom a saluer")
    args = p.parse_args()
    print(f"hello {args.name}")
if __name__ == "__main__":
    main()
