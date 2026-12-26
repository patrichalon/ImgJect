import argparse
import sys
from pathlib import Path
import injector as inj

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
        type = Path,
        help="path to the output file"
    )
    parser.add_argument(
    "-m", "--mode",
    required=True,
    type=int,
    choices=[0, 1],
    help="hide = 0, show = 1"
    )   
    return parser.parse_args(argv)

def validate_args(args):
    errors = []
    if args.mode == 0 and len(args.inputs) != 2:
        errors.append("hide mode requires exactly 2 inputs: picture and zip")
    if args.mode == 1 and len(args.inputs) != 1:
        errors.append("show mode requires exactly 1 input: the stego picture")

    for path in args.inputs:
        if not path.exists():
            errors.append(f"file not found on path {path}")
        elif not path.is_file():
            errors.append(f"path '{path}' didn't point to a file.")

    if not errors and args.inputs[0].suffix.lower() != ".png":
        errors.append("the picture must be a PNG")

    if args.output.exists() and args.output.is_dir():
        errors.append(f"output path '{args.output}' points to a directory, not a file")
    elif not args.output.parent.exists():
        errors.append(f"directory for output doesn't exists: {args.output.parent}")

    return errors


def sandbox(argsin, argsout, mode):
    if mode == 0:
        inj.hide_bytes_in_image(argsin[0], argsin[1], argsout)
    else:
        inj.show_bytes_in_image(argsin[0], argsout)


    

def main(argv : list[str] | None = None) ->int:
    args = parse_args(argv)
    errors = validate_args(args)

    if errors:
        for err in errors:
            print(f"error: {err}", file = sys.stderr)
        return 1
    try:
        #call here the merger with args.input and args.output
        sandbox(args.inputs, args.output, args.mode)
    except Exception as e:
        print(f"exception occured : {e}")
        return 2
    return 0

if __name__ == "__main__":
    raise SystemExit(main())