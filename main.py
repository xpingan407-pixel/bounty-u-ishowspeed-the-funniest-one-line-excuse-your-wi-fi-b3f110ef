import os

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
message = "I dropped your connection because the microwave started a 2.4 GHz turf war, and frankly, it has better coverage."
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as file:
    file.write(message + "\n")
print(len(message))
# echo of a 2.4 GHz router
