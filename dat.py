import json
import os

# Data Engineering specific categories
DE_CATEGORIES = {
    "1_Data_Schema": ["schema.sql", "models/", "table_definitions", ".avro", ".proto"],
    "2_ETL_Pipelines": ["dags/", "pipelines/", "transform.py", "extract.py", "load.py"],
    "3_Orchestration": ["docker-compose.yml", "airflow.cfg", "prefect.yaml", "dagster.yaml"],
    "4_Environment_Config": [".env", "settings.yaml", "connections.json", "credentials.example"],
    "5_Tests_and_Quality": ["tests/", "great_expectations/", "assertions.sql"]
}

def split_json_to_de_chunks(json_path, output_folder="data_eng_prompts"):
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    with open(json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    files = data.get("files", {})
    categorized = {cat: [] for cat in DE_CATEGORIES}
    other_logic = []

    for path, content in files.items():
        # Filter out heavy binary/lock files
        if any(x in path for x in ["package-lock.json", "venv/", "__pycache__", ".parquet"]):
            continue
        
        found = False
        for cat, triggers in DE_CATEGORIES.items():
            if any(t in path.lower() for t in triggers):
                categorized[cat].append((path, content))
                found = True
                break
        
        if not found:
            other_logic.append((path, content))

    # Save grouped files
    for cat, file_data in categorized.items():
        if not file_data: continue
        with open(f"{output_folder}/{cat}.md", "w", encoding='utf-8') as f:
            f.write(f"# DATA ENGINEERING CONTEXT: {cat.replace('_', ' ')}\n\n")
            for path, content in file_data:
                # Identify language for markdown blocks
                lang = "python" if path.endswith(".py") else "sql" if path.endswith(".sql") else "yaml"
                f.write(f"### Path: {path}\n```{lang}\n{content}\n```\n\n")

    # Save remaining logic (Node.js/Glue code)
    if other_logic:
        with open(f"{output_folder}/6_General_Logic.md", "w", encoding='utf-8') as f:
            f.write("# General Application Logic\n\n")
            for path, content in other_logic:
                f.write(f"### Path: {path}\n```\n{content}\n```\n\n")

if __name__ == "__main__":
    split_json_to_de_chunks('data.json')