import os
import fnmatch
import pathspec
import json


def crawl_local_files(
    directory,
    include_patterns=None,
    exclude_patterns=None,
    max_file_size=None,
    use_relative_paths=True,
    output_file=None,  # NEW
):
    """
    Crawl files in a local directory and optionally save results to JSON.

    Returns:
        dict: {"files": {filepath: content}}
    """
    if not os.path.isdir(directory):
        raise ValueError(f"Directory does not exist: {directory}")

    files_dict = {}

    # --- Load .gitignore ---
    gitignore_path = os.path.join(directory, ".gitignore")
    gitignore_spec = None
    if os.path.exists(gitignore_path):
        try:
            with open(gitignore_path, "r", encoding="utf-8-sig") as f:
                gitignore_patterns = f.readlines()
            gitignore_spec = pathspec.PathSpec.from_lines("gitwildmatch", gitignore_patterns)
            print(f"Loaded .gitignore patterns from {gitignore_path}")
        except Exception as e:
            print(f"Warning: Could not parse .gitignore: {e}")

    all_files = []
    for root, dirs, files in os.walk(directory):
        # Directory filtering
        excluded_dirs = set()
        for d in dirs:
            dirpath_rel = os.path.relpath(os.path.join(root, d), directory)

            if gitignore_spec and gitignore_spec.match_file(dirpath_rel):
                excluded_dirs.add(d)
                continue

            if exclude_patterns:
                for pattern in exclude_patterns:
                    if fnmatch.fnmatch(dirpath_rel, pattern):
                        excluded_dirs.add(d)
                        break

        for d in excluded_dirs:
            if d in dirs:
                dirs.remove(d)

        for filename in files:
            filepath = os.path.join(root, filename)
            all_files.append(filepath)

    total_files = len(all_files)
    processed_files = 0

    for filepath in all_files:
        relpath = os.path.relpath(filepath, directory) if use_relative_paths else filepath
        processed_files += 1

        # --- Exclusion ---
        if gitignore_spec and gitignore_spec.match_file(relpath):
            continue

        if exclude_patterns and any(fnmatch.fnmatch(relpath, p) for p in exclude_patterns):
            continue

        if include_patterns and not any(fnmatch.fnmatch(relpath, p) for p in include_patterns):
            continue

        if max_file_size and os.path.getsize(filepath) > max_file_size:
            continue

        try:
            with open(filepath, "r", encoding="utf-8-sig") as f:
                content = f.read()

            files_dict[relpath] = content

        except Exception as e:
            print(f"Warning: Could not read file {filepath}: {e}")

        percentage = int((processed_files / total_files) * 100)
        print(f"Progress: {processed_files}/{total_files} ({percentage}%)")

    result = {"files": files_dict}

    # --- Save to JSON if requested ---
    if output_file:
        try:
            with open(output_file, "w", encoding="utf-8") as f:
                json.dump(result, f, indent=2, ensure_ascii=False)
            print(f"\nSaved output to {output_file}")
        except Exception as e:
            print(f"Failed to save JSON: {e}")

    return result


if __name__ == "__main__":
    files_data = crawl_local_files(
        directory="C:/Users/ASUS/Downloads/adios-main",
        exclude_patterns={
            "*.pyc",
            "__pycache__/*",
            ".venv/*",
            ".git/*",
            "docs/*",
            "output/*",
        },
        output_file="local_crawl_output.json",  # 👈 Saves file here
    )

    print(f"\nFound {len(files_data['files'])} files.")
