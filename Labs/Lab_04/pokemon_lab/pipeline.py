#!/usr/bin/env python3

import sys
import update_portfolio
import generate_summary

def run_production_pipeline():
    print("Starting!", file=sys.stderr)
    print("Step 1: Running update_portfolio.py", file=sys.stderr)
    update_portfolio.main()
    print("Step 2: Running generate_summary.py", file=sys.stderr)
    generate_summary.main()
    print("Completed", file=sys.stderr)


if __name__ == "__main__":
    run_production_pipeline()
