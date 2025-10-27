import subprocess

scripts = [
    "get_feed.py",
    "chat_api.py",
]

for script in scripts:
    print(f"\n=== Running {script} ===")
    result = subprocess.run(["uv", "run", script])
    if result.returncode != 0:
        print(f" {script} failed with exit code {result.returncode}")
        break
    print(f"Finished {script}")
