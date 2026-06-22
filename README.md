# Adult Income Classification API

A simple Machine Learning API that predicts whether a person's income is greater than \$50K or less than/equal to \$50K using the Adult Income Dataset.

## Tech Stack

- Python
- Scikit-Learn
- FastAPI
- Pydantic
- Joblib
- uv
- Git

## Project Structure

```text
adult-income-api/
│
├── data/
│   └── adult.csv
│
├── models/
│   └── model.pkl
│
├── src/
│   ├── train.py
│   ├── predict.py
│   └── schema.py
│
├── app.py
├── pyproject.toml
├── uv.lock
└── README.md
```

## Train Model

```bash
uv run python src/train.py
```

Model artifact:

```text
models/model.pkl
```

## Run API

```bash
uv run uvicorn app:app --reload
```

Open Swagger UI:

```text
http://127.0.0.1:8000/docs
```

## Sample Request

```json
{
  "age": 35,
  "workclass": "Private",
  "education": "Bachelors",
  "occupation": "Sales",
  "hours_per_week": 40
}
```

## Sample Response

```json
{
  "prediction": ">50K"
}
```

## Reproduce on Another Machine

Clone the repository:

```bash
git clone <repository-url>
cd adult-income-api
```

Install dependencies:

```bash
uv sync
```

Run the API:

```bash
uv run uvicorn app:app --reload
```

## Features

- Model training using Scikit-Learn
- OneHotEncoding for categorical features
- Model serialization using Joblib
- Request validation using Pydantic
- FastAPI prediction endpoint
- Reproducible environment using uv
- Version controlled with Git

## Author

Muhammed Niyas V P