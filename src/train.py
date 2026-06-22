import pandas as pd
import joblib

from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

df = pd.read_csv("data/adult.csv")
df.rename(
    columns={"hours-per-week": "hours_per_week"},
    inplace=True)

features = [
    "age",
    "workclass",
    "education",
    "occupation",
    "hours_per_week"
]




X = df[features]
y = df["income"]

cat_cols = X.select_dtypes(include=["object", "string"]).columns
num_cols = X.select_dtypes(exclude="object").columns

preprocessor = ColumnTransformer(
    transformers=[
        (
            "cat",
            OneHotEncoder(handle_unknown="ignore"),
            cat_cols
        ),
        (
            "num",
            "passthrough",
            num_cols
        )
    ]
)

pipeline = Pipeline([
    ("preprocessor", preprocessor),
    ("model", RandomForestClassifier())
])

pipeline.fit(X, y)

joblib.dump(
    pipeline,
    "models/model.pkl"
)

print("Model Saved")
print(X.columns.tolist())