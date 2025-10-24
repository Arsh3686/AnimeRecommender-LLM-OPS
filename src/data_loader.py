import pandas as pd
class AnimeDataLoader:
    def __init__(self, original_csv_path, processed_csv_path):
        self.original_csv_path = original_csv_path
        self.processed_csv_path = processed_csv_path
    
    def load_and_process_csv(self):
        # Implement data loading and processing logic here
        df = pd.read_csv(self.original_csv_path, encoding='utf-8', on_bad_lines='skip').dropna()

        required_cols = {'Name', 'Genres', 'sypnopsis'}

        missing = required_cols - set(df.columns) 
        if missing:
            raise ValueError(f"Missing required columns: {missing}")
        
        df["combined_info"] = (
            "Title: " + df["Name"] + " Overview: " + df["sypnopsis"] + " Genres: " + df["Genres"]
        )

        df[["combined_info"]].to_csv(self.processed_csv_path, index=False, encoding="utf-8")

        return self.processed_csv_path