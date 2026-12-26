"""Point 2: Real CLI tool wiring argparse, weather_client & exit codes."""

import argparse
import sys

from weather_client import ApiError, celsius_to_fahrenheit, fetch_weather, parse_weather

SAMPLE_PAYLOAD = {"city": "Sydney", "temp_c": 25.0, "condition": "Sunny"}


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Look up city weather.")
    parser.add_argument("city", help="City name to query")
    parser.add_argument("-f", "--fahrenheit", action="store_true", help="Show Fahrenheit")
    parser.add_argument("--sample", action="store_true", help="Use offline sample data")
    return parser


def main() -> None:
    args = build_parser().parse_args()
    try:
        if args.sample:
            report = parse_weather({**SAMPLE_PAYLOAD, "city": args.city})
        else:
            report = fetch_weather(args.city)
    except ApiError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)

    if args.fahrenheit:
        temp = f"{celsius_to_fahrenheit(report.temp_c):.1f} F"
    else:
        temp = f"{report.temp_c:.1f} C"
    print(f"{report.city}: {temp} ({report.condition})")


if __name__ == "__main__":
    main()
