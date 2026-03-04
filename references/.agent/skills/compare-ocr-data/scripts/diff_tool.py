import json
import os
import sys

def compare_json(data1, data2, path=""):
    diffs = []
    
    # Handle type mismatch
    if type(data1) != type(data2):
        diffs.append({
            "path": path,
            "type": "type_mismatch",
            "old": str(type(data1)),
            "new": str(type(data2))
        })
        return diffs

    if isinstance(data1, dict):
        keys = sorted(set(data1.keys()) | set(data2.keys()))
        for key in keys:
            new_path = f"{path}.{key}" if path else key
            if key not in data1:
                diffs.append({"path": new_path, "type": "added", "value": data2[key]})
            elif key not in data2:
                diffs.append({"path": new_path, "type": "removed", "value": data1[key]})
            else:
                diffs.extend(compare_json(data1[key], data2[key], new_path))
    elif isinstance(data1, list):
        if len(data1) != len(data2):
            diffs.append({
                "path": path,
                "type": "length_mismatch",
                "old_len": len(data1),
                "new_len": len(data2)
            })
        
        # Compare element by element
        max_len = max(len(data1), len(data2))
        for i in range(max_len):
            current_path = f"{path}[{i}]"
            if i < len(data1) and i < len(data2):
                diffs.extend(compare_json(data1[i], data2[i], current_path))
            elif i < len(data1):
                diffs.append({"path": current_path, "type": "element_removed", "value": data1[i]})
            else:
                diffs.append({"path": current_path, "type": "element_added", "value": data2[i]})
    else:
        if data1 != data2:
            diffs.append({
                "path": path,
                "type": "value_mismatch",
                "old": data1,
                "new": data2
            })
    return diffs

def main(file1_path, file2_path, output_path):
    if not os.path.exists(file1_path):
        print(f"Error: File 1 does not exist: {file1_path}")
        return
    if not os.path.exists(file2_path):
        print(f"Error: File 2 does not exist: {file2_path}")
        return

    try:
        with open(file1_path, 'r', encoding='utf-8') as f1:
            data1 = json.load(f1)
        with open(file2_path, 'r', encoding='utf-8') as f2:
            data2 = json.load(f2)
    except json.JSONDecodeError as e:
        print(f"Error decoding JSON: {e}")
        return

    diffs = compare_json(data1, data2)

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    report = {
        "summary": {
            "file1": file1_path,
            "file2": file2_path,
            "total_differences": len(diffs)
        },
        "differences": diffs
    }

    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(report, f, indent=4, ensure_ascii=False)
    
    print(f"Comparison complete. Found {len(diffs)} differences.")
    print(f"Report saved to: {output_path}")

if __name__ == "__main__":
    if len(sys.argv) < 4:
        print("Usage: python diff_tool.py <file1_path> <file2_path> <output_path>")
    else:
        main(sys.argv[1], sys.argv[2], sys.argv[3])
