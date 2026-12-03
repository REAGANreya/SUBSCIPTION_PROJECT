# 🚀 Customer Subscription Prediction System

### Machine Learning Powered Django Web Application

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white)
![Scikit-learn](https://img.shields.io/badge/Scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)

![Status](https://img.shields.io/badge/Status-Development-blueviolet?style=flat-square)
![Interface](https://img.shields.io/badge/Interface-Dark%20Theme-6C63FF?style=flat-square)
![Project](https://img.shields.io/badge/Project-Machine%20Learning-success?style=flat-square)

---

## 📌 About the Project

The **Customer Subscription Prediction System** is a machine learning web application developed using Python and Django.

It predicts whether a customer is likely to subscribe to a service based on demographic information, income, internet usage, previous customer interactions, contact duration, and engagement level.

The application integrates a trained **Logistic Regression model** into a modern dark-themed Django interface, allowing users to generate predictions and view subscription probabilities.

Its main purpose is to demonstrate how machine learning can support customer analysis and data-driven marketing decisions.

## ✨ Key Features

| Feature | Description |
|:---|:---|
| 🎯 Customer Prediction | Predicts whether a customer will subscribe |
| 📊 Probability Analysis | Displays subscription probability |
| 🖥️ Interactive Dashboard | Central application interface |
| 📜 Prediction History | Stores previous customer predictions |
| 📈 Analytics | Summarizes recorded prediction activity |
| 🤖 Model Information | Provides details about the deployed model |
| 🌙 Dark Interface | Modern and professional user experience |
| ⚙️ Django Admin | Management of application records |

## 🧠 Machine Learning Model

The application uses a trained **Logistic Regression Classifier**.

The model and preprocessing scaler are loaded from saved `.joblib` files. This allows the application to make predictions without retraining the model every time it starts.

### Input Features

| No. | Feature | Description |
|---:|:---|:---|
| 1 | Age | Customer's age |
| 2 | Monthly Income | Monthly income in UGX |
| 3 | Internet Usage | Internet consumption in GB |
| 4 | Previous Contacts | Number of previous customer contacts |
| 5 | Contact Duration | Duration of customer interaction in minutes |
| 6 | Engagement Score | Customer engagement score (1–10) |

### 🎯 Prediction Outputs

- **Subscribed:** Customer is predicted to subscribe.
- **Not Subscribed:** Customer is predicted not to subscribe.
- **Subscription Probability:** Estimated probability of subscription.
- **Non-Subscription Probability:** Estimated probability of non-subscription.

## 🛠️ Technologies Used

| Technology | Purpose |
|:---|:---|
| 🐍 Python | Core programming language |
| 🌐 Django | Backend web framework |
| 🤖 Scikit-learn | Machine learning |
| 🐼 Pandas | Data processing |
| 📦 Joblib | Loading saved model files |
| 🗄️ SQLite | Application database |
| 🎨 HTML5 & CSS3 | Frontend development |
| ⚡ JavaScript | Frontend interactions |

## 📂 Project Structure

```text
Customer_Subscription_Django/
│
├── config/                  # Django project configuration
│
├── predictor/               # Main application
│   ├── migrations/
│   ├── templates/
│   ├── static/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
│
├── selected_model.joblib    # Trained ML model
├── scaler.joblib            # Feature scaling object
├── manage.py                # Django management script
├── requirements.txt         # Project dependencies
├── README.md                # Project documentation
└── .gitignore
```

## ⚙️ Installation and Setup

Follow these steps to run the project locally.

### 1. Clone the Repository

```bash
git clone https://github.com/REAGANreya/Customer_Subscription_Django.git
```

### 2. Navigate into the Project

```bash
cd Customer_Subscription_Django
```

### 3. Create a Virtual Environment

```bash
python3 -m venv venv
```

Activate it on Linux:

```bash
source venv/bin/activate
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Apply Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Start the Development Server

```bash
python manage.py runserver
```

### 7. Access the Application

Open your browser and visit:

**http://127.0.0.1:8000/**

## 🔬 How the Prediction Works

```text
Customer Information
        |
        v
Input Validation
        |
        v
Pandas DataFrame
        |
        v
StandardScaler
        |
        v
Logistic Regression Model
        |
        v
Subscription Prediction
        |
        v
Probability Results
```

The application follows the same feature order and preprocessing approach used during model training to maintain consistency between training and prediction.

## 📊 Dataset Information

The original project was developed using customer subscription data.

The trained model and scaler are included in the repository. The original training dataset is not included in this package.

The deployed application uses the saved model artifacts to generate individual customer predictions without requiring the original dataset.

## 🎯 Project Objectives

1. Develop a machine learning model to predict customer subscription behaviour.
2. Integrate the trained model into a Django web application.
3. Develop a user-friendly interface for customer information input.
4. Generate subscription predictions and probability estimates.
5. Store prediction records for further analysis.

## 🔮 Future Improvements

- [ ] Deploy the application to a cloud hosting platform.
- [ ] Integrate additional machine learning algorithms.
- [ ] Introduce user authentication and role management.
- [ ] Improve interactive analytics and visualizations.
- [ ] Add model performance monitoring.
- [ ] Integrate real-time customer data.

## 👨‍💻 Developer

**YABIRAKU REAGAN**

🎓 Data Science Management & Analytics Student  
🏫 Uganda Institute of Information and Communications Technology (UICT)

[![GitHub](https://img.shields.io/badge/GitHub-REAGANreya-181717?style=for-the-badge&logo=github)](https://github.com/REAGANreya)

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin)](https://www.linkedin.com/in/yabiraku-reagan-1062b0438/)

---

### 💡 Turning Customer Data into Meaningful Predictions

**Built with Python, Django and Machine Learning.** 🚀
