import os
import argparse


def dir_and_files(first: int, last: int, filenames=("README.md", "main.py")) -> None:
    """Create numbered directories and files.

    Creates directories named like "01_", "02_", ... (zero-padded to 2 digits)
    for all numbers in the inclusive range [first, last]. Inside each directory,
    creates empty files listed in `filenames` if they do not already exist.

    Parameters:
    - first: starting number (inclusive)
    - last: ending number (inclusive)
    - filenames: iterable of file names to create inside each directory
    """
    if first > last:
        first, last = last, first

    for number in range(first, last + 1):
        dir_number = str(number).zfill(2)
        dir_name = f"{dir_number}_"

        # Create the directory if it doesn't exist
        os.makedirs(dir_name, exist_ok=True)

        # Create the specified files if they don't exist
        for fname in filenames:
            path = os.path.join(dir_name, fname)
            if not os.path.exists(path):
                with open(path, "w", encoding="utf-8"):
                    pass


def main() -> None:
    parser = argparse.ArgumentParser(description="Create numbered directories with files.")
    parser.add_argument("--first", type=int, help="Starting number (inclusive)")
    parser.add_argument("--last", type=int, help="Ending number (inclusive)")
    parser.add_argument(
        "--files",
        nargs="*",
        default=["README.md", "main.py"],
        help="File names to create in each directory",
    )
    args = parser.parse_args()
    dir_and_files(args.first, args.last, tuple(args.files))


if __name__ == "__main__":
    main()
