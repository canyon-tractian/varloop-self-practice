"""LeetCode test set (newfacade/LeetCodeDataset, 228 problems dated 2024-08 to 2025-03, with the dataset's own tests) in the
bench's item format. An outside, trusted, harder coding test: the model wrote neither the problems nor the tests."""
import json, re, collections
rows = [json.loads(l) for l in open("ext/leetcode/LeetCodeDataset-test.jsonl")]
items = []
for r in rows:
    q = ("Solve this problem by completing the given Python class. Reply with the full code in one ```python block. "
         "Standard library only; do not import sys or os.\n\n" + r["problem_description"].strip() + "\n\n" + r["starter_code"].rstrip() + "\n")
    items.append({"id": "lc-" + r["task_id"], "fam": "lc", "q": q, "ans": "", "split": "outside",
                  "meta": {"difficulty": r["difficulty"], "date": r["estimated_date"]},
                  "pre": r["prompt"], "tests": r["test"] + f"\ncheck({r['entry_point']})\n"})
json.dump(items, open("ext/lc.json", "w"))
import runcode
print(len(items), collections.Counter(i["meta"]["difficulty"] for i in items))
print("dataset preambles that my screen would have blocked (they are trusted, so they run outside the screen):", sum(bool(runcode.BLOCKED.search(i["pre"])) for i in items))
# the dataset's own reference solutions must pass through the same scoring path
import benchlib
ok = sum(benchlib.score(i, "```python\n" + r["completion"] + "\n```", "think") for i, r in zip(items, rows))
print("dataset reference solutions passing my scorer:", ok, "of", len(items))
