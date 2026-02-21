import pandas as pd
class AnimeDataLoader:
    def __init__(self, original_csv:str,processes_csv:str):
        self.original_csv = original_csv
        self.processed_csv = processes_csv


    def load_and_process(self):
        df = pd.read_csv(self.original_csv, encoding='utf-8', on_bad_lines='skip').dropna()
        required_columns = {'Name', 'Genres', 'Synopsis'}
        missing = required_columns-set(df.columns)

        if missing:
            raise ValueError(f"Missing column in CSV file: {missing}")

        #combinding the required columns into a single column called 'combined_info' which will be used for embedding generation
        df['combined_info'] = (
            "Title: " + df['Name'] + " Overview: " + df["Synopsis"]+ " Genres: " + df['Genres']
        )

        df[['combined_info']].to_csv(self.processed_csv, index=False, encoding='utf-8')

        return self.processed_csv
    