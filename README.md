# Network Security: Phishing Website Detection

An end-to-end machine learning project that predicts whether a website is phishing or legitimate from 30 website features. It covers the training pipeline, experiment tracking, a FastAPI web app and CI/CD deployment on AWS.

## Features

- Training pipeline: data ingestion (MongoDB), validation (schema and KS drift test), transformation (KNN imputer) and model training
- Compares Random Forest, Decision Tree, Gradient Boosting, Logistic Regression and AdaBoost
- Experiment tracking with MLflow
- Uploads artifacts and models to Amazon S3
- Dark-themed web interface for CSV predictions
- Docker image deployed to EC2 through Amazon ECR and GitHub Actions

## Tech stack

Python, scikit-learn, pandas, FastAPI, Jinja2, MongoDB Atlas, MLflow, Docker, AWS (S3, ECR, EC2), GitHub Actions

## Project structure

```
networksecurity/     pipeline components, config, utilities, S3 sync
templates/           web interface
data_schema/         expected columns
Network_Data/        source dataset
final_models/        trained model and preprocessor
app.py               FastAPI app
push_data.py         loads the dataset into MongoDB
.github/workflows/   CI/CD pipeline
```

## Run locally

You need Python 3.13, a MongoDB connection string and, for S3 uploads, a configured AWS CLI.

```bash
git clone <your-repo-url>
cd <repo-folder>
python -m venv venv
venv\Scripts\activate        # Linux/macOS: source venv/bin/activate
pip install -r requirements.txt
```

Create a `.env` file:

```
MONGODB_URI=your-connection-string
```

Set `TRAINING_BUCKET_NAME` in `networksecurity/constant/training_pipeline/__init__.py` to your own S3 bucket, then:

```bash
python push_data.py    # first time only
python app.py
```

Open http://localhost:8000.

## Routes

| Route | Method | Purpose |
|---|---|---|
| `/` | GET | Upload page |
| `/predict` | POST | Predict from an uploaded CSV |
| `/train` | GET | Run the training pipeline |
| `/docs` | GET | API documentation |

The CSV for `/predict` must contain the 30 feature columns, without the `Result` column.

## Docker

```bash
docker build -t networksecurity .
docker run -p 8000:8000 --env-file .env networksecurity
```

## Deployment

A push to `main` builds the image, pushes it to Amazon ECR and runs it on a self-hosted EC2 runner, served on port 8080.

Required GitHub secrets: `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_REGION`, `AWS_ECR_LOGIN_URI`, `ECR_REPOSITORY_NAME`, `MONGODB_URI`

## Limitations

- `/train` has no authentication, so restrict access to the server.
- The CI job's lint and test steps are placeholders.

## Author

Rudra Bhavsar
