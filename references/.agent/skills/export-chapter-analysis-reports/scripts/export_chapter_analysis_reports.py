import os

def export_reports(df, output_dir, base_filename):
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        
    csv_path = os.path.join(output_dir, f"{base_filename}.csv")
    json_path = os.path.join(output_dir, f"{base_filename}.json")
    
    # Export to CSV
    df.to_csv(csv_path, index=False, encoding='utf-8-sig')
    print(f"Exported CSV: {csv_path}")
    
    # Export to JSON
    df.to_json(json_path, orient='records', force_ascii=False, indent=4)
    print(f"Exported JSON: {json_path}")
