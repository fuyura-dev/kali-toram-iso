#!/usr/bin/env python3

import argparse
import os

def main():
    p = argparse.ArgumentParser(description="Add a 'Live (toram)' entry to a Kali ISO")
    p.add_argument("input_iso", help="Path to input ISO")
    p.add_argument("-o", "--output", help="Path to output ISO")
    p.add_argument("-v", "--verbose", action="store_true")
    args=p.parse_args()

    if args.verbose:
        print("[+] Verbose mode ON")

    print("[+] testseststetestett")

if __name__ == "__main__":
    main()