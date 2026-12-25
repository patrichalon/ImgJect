import argparse
import sys
from pathlib import Path

def parse_args(argv : list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description= "get files to merge")
    parser.add_argument(
        "inputs",
        nargs="+",
        type =Path,
        help = "paths to merge files (min 2)"
    )
    parser.add_argument(
        "-o",
        "--output",
        required=True,
        help="path to the output file"
    )
    return parser.parse_args(argv)

def validate_args(args:argparse.Namespace)-> list[str]:
    errors: list[str] = []
    if len(args.inputs) < 2:
        errors.append("minimum of two arguments required: picture path and zip path")

    for path in args.inputs:
        if not path.exists():
            errors.append(f"file not found on path {path}")
        elif not path.is_file():
            errors.append(f"path '{path}' didn't point to a file.")

    if args.output.exists() and args.output.is_dir():
        errors.append(f"output path '{args.output}' points to a directory, not a file")
    elif not args.output.parent.exists():
        errors.append(f"directory for output doesn't exists: {args.output.parent}")

    return errors

def sandbox(argsin , argsout):
    print(f"input = {argsin}")
    print()
    print(f"output = {argsout}")

def main(argv : list[str] | None = None) ->int:
    args = parse_args(argv)
    errors = validate_args(args)

    if errors:
        for err in errors:
            print(f"error: {err}", file = sys.stderr)
        return 1
    try:
        #call here the merger with args.input and args.output
        sandbox(args.inputs , args.output)
    except Exception as e:
        print(f"exception occured : {e}")
        return 2
    return 0

if __name__ == "__main__":
    raise SystemExit(main())