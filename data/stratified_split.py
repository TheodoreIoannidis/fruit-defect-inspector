# Split data into train/val/test

import pandas as pd
from sklearn.model_selection import train_test_split

def split(csv_path, train_size=0.7, val_size=0.15, test_size=0.15, random_state=42):
    
    df = pd.read_csv(csv_path)
    df = df.loc[df["is_valid"]]

    train_df, val_test_df = train_test_split(df, train_size=train_size, random_state=random_state, stratify=df["label"])
    val_df, test_df = train_test_split(val_test_df, train_size=0.5, random_state=random_state, stratify=val_test_df["label"])

    train_df["split"] = "train"
    val_df["split"] = "val"
    test_df["split"] = "test"

    combined_df = pd.concat([train_df, val_df, test_df], ignore_index=True)
    combined_df.to_csv(csv_path.replace("raw", "split"), index=False)
    print("Split summary")
    print("-------------")
    print(f"Total valid images: {len(df)}")
    print(f"Train: {len(train_df)}")
    print(f"Val: {len(val_df)}")
    print(f"Test: {len(test_df)}")

if __name__ == "__main__":
    split("data/metadata/orange_fruit_manifest_raw.csv")