from torch.utils.data import Dataset
from typing import Any, Tuple, Optional
import pandas as pd
from PIL import Image
from pathlib import Path

class OrangeDataset(Dataset):
    def __init__(self,
                csv_path: str | Path,
                split: str ='train',
                transform: Optional[callable] = None,
                label_map: Optional[dict[str, int]]= None,
    )-> None:
        self.csv_path = Path(csv_path)
        self.label_map = label_map
        self.transform = transform
        self.split = split

        df = pd.read_csv(self.csv_path)
        self.data = df[df["split"] == split]. reset_index(drop=True)

        if self.data.empty:
            raise ValueError(f"No samples found for {self.split} split")
        
        if label_map is None:
            labels = sorted(df["label"].unique())
            self.label_map = {label: idx for idx, label in enumerate(labels)}
        else:
            self.label_map = label_map

    def __getitem__(self, idx: int)-> Tuple[Any, Any]:
        sample = self.data.iloc[idx]
        
        img_path = sample['image_path']
        label_name = sample['label']
        label = self.label_map[label_name]

        img = Image.open(img_path).convert('RGB')
        if self.transform:
            img = self.transform(img)

        return img, label

    def __len__(self)-> int:
        return len(self.data)