import json
import os

# Configuration: Grouping files by their role in the project
CATEGORIES = {
    "1_Project_Manifests": ["package.json", "appsscript.json", "jest.config.json"],
    "2_Lint_And_Style": [".eslintrc.json", ".prettierrc.json", ".editorconfig", ".eslintignore", ".prettierignore"],
    "3_Build_And_Deploy": ["deploy-ui.mjs", "license-config.json", ".claspignore"],
    "4_Documentation": ["CODE_OF_CONDUCT.md", "CONTRIBUTING.md", "LICENSE", "license-header.txt"]
}

def split_json_to_llm_chunks(json_path, output_folder="llm_prompts"):
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    with open(json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    files = data.get("files", {})
    categorized = {cat: [] for cat in CATEGORIES}
    source_code = []

    for path, content in files.items():
        # Step 1: Ignore the "Token Killer" (package-lock is too big for small models)
        if "package-lock.json" in path:
            continue
        
        # Step 2: Categorize
        found = False
        for cat, triggers in CATEGORIES.items():
            if any(t in path for t in triggers):
                categorized[cat].append((path, content))
                found = True
                break
        
        if not found:
            source_code.append((path, content))

    # Step 3: Write Markdown files for each chunk
    for cat, file_data in categorized.items():
        if not file_data: continue
        with open(f"{output_folder}/{cat}.md", "w", encoding='utf-8') as f:
            f.write(f"# Context Chunk: {cat}\n\n")
            for path, content in file_data:
                ext = path.split('.')[-1] if '.' in path else ''
                f.write(f"### File: {path}\n```{ext}\n{content}\n```\n\n")

    # Step 4: Write Source Code in smaller batches if needed
    if source_code:
        with open(f"{output_folder}/5_Source_Logic.md", "w", encoding='utf-8') as f:
            f.write("# Context Chunk: Source Logic\n\n")
            for path, content in source_code:
                ext = path.split('.')[-1]
                f.write(f"### File: {path}\n```{ext}\n{content}\n```\n\n")

    print(f"Done! Chunks created in the '{output_folder}' folder.")

if __name__ == "__main__":
    # Ensure your big file is named 'data.json' or change this path
    split_json_to_llm_chunks('local_crawl_output.json')