import pandas as pd
from config import OUTPUT_FILE


def save_to_excel(jobs):

    df = pd.DataFrame(jobs)

    df.drop_duplicates(inplace=True)

    df.to_excel(OUTPUT_FILE, index=False)

    print(f"✅ Saved {len(df)} jobs to {OUTPUT_FILE}")