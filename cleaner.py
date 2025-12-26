import re

text = "keywords : Work,People Operation, People Operation, People Operations, People Operations, Staffing Operations(People)Culture/Staffing"

# abbreviation map (extend as needed)
abbr_map = {
    "People Operation": "People Operations",
    "Ops": "Operations",
}

# 1. Remove prefix like "keywords :"
text = re.sub(r"^\s*keywords\s*:\s*", "", text, flags=re.I)

# 2. Replace parentheses, slashes, and multiple spaces with commas
text = re.sub(r"[()/]", ",", text)
text = re.sub(r"\s+", " ", text)

# 3. Split into items
parts = re.split(r",|\s{2,}", text)

cleaned = []
for p in parts:
    p = p.strip()
    if not p:
        continue
    
    # Title Case
    p = p.title()

    # Apply abbreviation replacements
    for k, v in abbr_map.items():
        if p == k:
            p = v
    
    cleaned.append(p)

# 4. Remove duplicates while keeping order
final_list = list(dict.fromkeys(cleaned))

# 5. Output clean comma-separated string
output = ", ".join(final_list)
print(output)