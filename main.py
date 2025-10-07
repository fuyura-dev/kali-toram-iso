#!/usr/bin/env python3

import argparse, sys, shutil, subprocess, os, tempfile


def run(cmd, verbose=False):
    if verbose:
        print("[+]", " ".join(cmd))
    subprocess.run(cmd, check=True)


def extract_iso(iso_path, work_dir, verbose=False):
    os.makedirs(work_dir, exist_ok=True)
    run(["7z", "x", str(iso_path), f"-o{work_dir}"], verbose=verbose)

    print("[+] Extracted files:")
    for p in sorted(os.listdir(work_dir)):
        print("   ", p)


def check_deps():
    missing = []
    for dep in ("7z", "mkisofs"):
        if shutil.which(dep) is None:
            missing.append(dep)

    if missing:
        print("Error: Missing dependencies:", ", ".join(missing))
        exit(1)
    print("[+] All dependencies found")


def main():
    p = argparse.ArgumentParser(description="Add a 'Live (toram)' entry to a Kali ISO")
    p.add_argument("input_iso", help="Path to input ISO")
    p.add_argument("-o", "--output", help="Path to output ISO")
    p.add_argument("-v", "--verbose", action="store_true")
    args = p.parse_args()

    if args.verbose:
        print("[+] Verbose mode ON")

    check_deps()

    tmp = tempfile.mkdtemp(prefix="kali-toram-")
    print("[+] extracting to", tmp)
    extract_iso(args.input_iso, tmp, verbose=args.verbose)
    print("[+] ", tmp)


if __name__ == "__main__":
    main()
