import json
import pandas as pd

train_path = "train.json"
test_path = "test.json"      

with open(train_path, "r", encoding="utf8") as f:
    train_data = json.load(f)

with open(test_path, "r", encoding="utf8") as f:
    test_data = json.load(f)

df_train = pd.DataFrame(train_data)
df_test = pd.DataFrame(test_data)

df_train = df_train.rename(columns={"Sentence": "text", "Emotion": "label"})
df_test = df_test.rename(columns={"Sentence": "text", "Emotion": "label"})

df = pd.concat([df_train, df_test], ignore_index=True)

df.to_csv("huggingface_classification_data.csv", index=False, encoding="utf8")