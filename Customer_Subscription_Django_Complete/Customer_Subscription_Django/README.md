# SubscriptIQ — Customer Subscription Prediction

A Django web application built around the existing Customer Subscription Prediction project. It reuses the saved Logistic Regression classifier (`selected_model.joblib`) and its matching fitted `StandardScaler` (`scaler.joblib`); it does **not** retrain the model.

## Features

- Professional responsive dark dashboard
- Customer subscription prediction form
- Prediction result with subscribed / not-subscribed probabilities
- SQLite prediction history
- Analytics based on predictions recorded in this application
- About/model information page
- Django admin for reviewing saved prediction records
- Original notebook, technical report and command-line app preserved in `original_project_files/`

## Model inputs

The application passes inputs to the scaler and model in this exact order:

1. `Age`
2. `Monthly_Income`
3. `Internet_Usage`
4. `Previous_Contacts`
5. `Contact_Duration`
6. `Engagement_Score`

Monthly income is in UGX. Engagement score must be between 1 and 10.

## Requirements

- Python 3.10 or later
- The Python packages in `requirements.txt`
- The two model artifact files at the project root

The model artifacts were reported as serialized with scikit-learn 1.9.0. The requirements file pins that version to reduce model-loading compatibility problems. If your Python version cannot install that version, use a compatible Python environment rather than silently changing the model library version.

## Run locally (Linux / Kali)

Open a terminal in this folder:

```bash
python3 --version
python3 -m venv venv
source venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python manage.py check
python manage.py migrate
python manage.py runserver
```

Open `http://127.0.0.1:8000/` in your browser.

For Windows PowerShell, activate the environment with:

```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python manage.py check
python manage.py migrate
python manage.py runserver
```

## Optional administrator account

```bash
python manage.py createsuperuser
```

Then visit `http://127.0.0.1:8000/admin/`.

## Important notes

- The uploaded archive did not contain the original CSV dataset. Prediction works from the saved model and scaler; dashboard analytics summarize predictions saved through this website, not the original training dataset.
- SQLite database `db.sqlite3` is created locally after running migrations. It is not included in the source archive.
- `DEBUG = True` and the development secret key are for local development only. Before public deployment, set `DEBUG = False`, use an environment-based secret key, configure `ALLOWED_HOSTS`, and serve static files securely.
- This is a decision-support estimate, not a guarantee of customer behaviour.
