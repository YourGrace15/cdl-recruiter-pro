#!/usr/bin/env python3
"""
Class A CDL Driver Sourcing Script
Finds available Class A CDL drivers who are looking for a new job.

Usage:
    python3 search_cdl_drivers.py
    python3 search_cdl_drivers.py --location "Dallas TX" --endorsement Hazmat
    python3 search_cdl_drivers.py --location "Atlanta" --open
"""

import argparse
import webbrowser
from urllib.parse import quote_plus

def build_search_links(location="", endorsement="", extra=""):
    """Return high-value search URLs focused on available drivers looking for work."""
    loc = location.strip()
    end = endorsement.strip()
    extra = extra.strip()

    available_phrases = [
        '"looking for work" OR "available immediately" OR "seeking employment" OR "open to opportunities"',
        '"class a" OR "CDL-A" OR "CDL A" driver',
        'resume OR "available for hire"'
    ]

    base_query_parts = ['"class a" OR "CDL-A" driver']
    if end:
        base_query_parts.append(end)
    if loc:
        base_query_parts.append(loc)
    if extra:
        base_query_parts.append(extra)

    available_query = " ".join(base_query_parts + [available_phrases[0]])

    links = [
        ("Google - Available Drivers", 
         f"https://www.google.com/search?q={quote_plus(available_query)}"),
        ("Google - LinkedIn Profiles (Available)", 
         f"https://www.google.com/search?q={quote_plus(f'site:linkedin.com/in \"class a\" OR \"CDL-A\" driver ({available_phrases[0]}) {loc}')}"),
        ("Indeed - Drivers Seeking Jobs", 
         f"https://www.indeed.com/jobs?q={quote_plus('Class A CDL driver available ' + end + ' ' + loc)}"),
        ("LinkedIn - People Looking", 
         f"https://www.linkedin.com/search/results/people/?keywords={quote_plus('Class A CDL driver looking for work ' + end + ' ' + loc)}"),
        ("DuckDuckGo - Available Drivers", 
         f"https://duckduckgo.com/?q={quote_plus(available_query)}"),
        ("Bing - Seeking Employment", 
         f"https://www.bing.com/search?q={quote_plus('\"class a cdl\" (\"looking for work\" OR available) ' + loc)}"),
        ("Facebook Groups - CDL Jobs", 
         f"https://www.facebook.com/search/groups/?q={quote_plus('CDL drivers looking for work ' + loc)}"),
        ("Google - Resume Search", 
         f"https://www.google.com/search?q={quote_plus(f'\"class a\" OR \"CDL-A\" driver resume (available OR \"looking for\") {loc}')}"),
    ]
    return links


def main():
    parser = argparse.ArgumentParser(description="Find available Class A CDL drivers looking for a new job")
    parser.add_argument("--location", "-l", default="", help="City, state, or region")
    parser.add_argument("--endorsement", "-e", default="", help="Hazmat, Tanker, Doubles, etc.")
    parser.add_argument("--extra", default="", help="Additional keywords (OTR, team, regional, etc.)")
    parser.add_argument("--open", action="store_true", help="Open the top searches in your browser")
    args = parser.parse_args()

    print("=" * 70)
    print("  AVAILABLE CLASS A CDL DRIVERS - LOOKING FOR WORK")
    print("=" * 70)
    print(f"Location     : {args.location or 'Any'}")
    print(f"Endorsement  : {args.endorsement or 'Any'}")
    print(f"Extra        : {args.extra or 'None'}")
    print("=" * 70)

    links = build_search_links(args.location, args.endorsement, args.extra)

    print("\nSearch links focused on available drivers:\n")
    for i, (name, url) in enumerate(links, 1):
        print(f"{i}. {name}")
        print(f"   {url}\n")

    if args.open:
        print("Opening top 4 searches in your browser...")
        for name, url in links[:4]:
            webbrowser.open(url)

    print("-" * 70)
    print("These searches target drivers who are:")
    print("  • Looking for work / available immediately")
    print("  • Seeking employment or open to opportunities")
    print("  • Posting resumes or actively job hunting")
    print("-" * 70)
    print("Tip: Check LinkedIn and Indeed first for the most active candidates.")


if __name__ == "__main__":
    main()
