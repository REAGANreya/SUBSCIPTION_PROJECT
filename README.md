# 🚀 Customer Subscription Prediction System

\<p align="center">
&#x20; \<strong>A Machine Learning Powered Django Web Application for Predicting Customer Subscription Behaviour\</strong>
\</p>

\<p align="center">
&#x20; \<img src="[https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python&logoColor=white](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge\&logo=python\&logoColor=white)" />
&#x20; \<img src="[https://img.shields.io/badge/Django-Web_Framework-092E20?style=for-the-badge&logo=django&logoColor=white](https://img.shields.io/badge/Django-Web_Framework-092E20?style=for-the-badge\&logo=django\&logoColor=white)" />
&#x20; \<img src="[https://img.shields.io/badge/Machine_Learning-Scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white](https://img.shields.io/badge/Machine_Learning-Scikit--learn-F7931E?style=for-the-badge\&logo=scikitlearn\&logoColor=white)" />
&#x20; \<img src="[https://img.shields.io/badge/Database-SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white](https://img.shields.io/badge/Database-SQLite-003B57?style=for-the-badge\&logo=sqlite\&logoColor=white)" />
\</p>

\<p align="center">
&#x20; \<img src="[https://img.shields.io/badge/Project-Completed-success?style=flat-square](https://img.shields.io/badge/Project-Completed-success?style=flat-square)" />
&#x20; \<img src="[https://img.shields.io/badge/Interface-Dark_Theme-6C63FF?style=flat-square](https://img.shields.io/badge/Interface-Dark_Theme-6C63FF?style=flat-square)" />
&#x20; \<img src="[https://img.shields.io/badge/Status-Development-blueviolet?style=flat-square](https://img.shields.io/badge/Status-Development-blueviolet?style=flat-square)" />
\</p>

---

## 📌 About the Project

The **Customer Subscription Prediction System** is a machine learning web application developed using Python and Django.

It predicts whether a customer is likely to subscribe to a service based on demographic information, income, internet usage, previous customer interactions, contact duration, and engagement level.

The application integrates a trained **Logistic Regression model** into a modern, dark-themed Django interface, allowing users to generate predictions and view subscription probabilities.

The main goal is to demonstrate how machine learning can support customer analysis and data-driven marketing decisions.

## ✨ Key Features

| Feature                   | Description                                      |
| ------------------------- | ------------------------------------------------ |
| 🎯 Customer Prediction    | Predicts whether a customer will subscribe       |
| 📊 Probability Analysis   | Displays subscription probability                |
| 🖥️ Interactive Dashboard | Provides access to the main application features |
| 📜 Prediction History     | Stores previous customer predictions             |
| 📈 Analytics              | Summarizes recorded prediction activity          |
| 🤖 Model Information      | Provides details about the deployed model        |
| 🌙 Dark Interface         | Professional dark-themed user experience         |
| ⚙️ Django Admin           | Administrative management of application records |

## 🧠 Machine Learning Model

The application uses a trained **Logistic Regression Classifier**.

The model and preprocessing scaler are loaded from saved `.joblib` files. This means the application can make predictions without retraining the model every time it starts.

### Input Features

| No. | Feature           | Description                                 |
| --: | ----------------- | ------------------------------------------- |
|   1 | Age               | Customer's age                              |
|   2 | Monthly Income    | Monthly income in UGX                       |
|   3 | Internet Usage    | Internet consumption in GB                  |
|   4 | Previous Contacts | Number of previous customer contacts        |
|   5 | Contact Duration  | Duration of customer interaction in minutes |
|   6 | Engagement Score  | Customer engagement score (1–10)            |

### Prediction Results

\<details>
\<summary>🔍 View prediction outputs\</summary>

- **Subscribed:** The model predicts that the customer is likely to subscribe.
- **Not Subscribed:** The model predicts that the customer is unlikely to subscribe.
- **Subscription Probability:** Estimated probability of subscription.
- **Non-Subscription Probability:** Estimated probability of not subscribing.

\</details>

## 🛠️ Technologies Used

\<p>   \<img src="[https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white](https://img.shields.io/badge/Python-3776AB?style=for-the-badge\&logo=python\&logoColor=white)" />   \<img src="[https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white](https://img.shields.io/badge/Django-092E20?style=for-the-badge\&logo=django\&logoColor=white)" />   \<img src="[https://img.shields.io/badge/Scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white](https://img.shields.io/badge/Scikit--learn-F7931E?style=for-the-badge\&logo=scikitlearn\&logoColor=white)" />   \<img src="[https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white](https://img.shields.io/badge/Pandas-150458?style=for-the-badge\&logo=pandas\&logoColor=white)" />   \<img src="[https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge\&logo=html5\&logoColor=white)" />   \<img src="[https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge\&logo=css3\&logoColor=white)" />   \<img src="[https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge\&logo=sqlite\&logoColor=white)" /> \</p>

| Technology   | Application               |
| ------------ | ------------------------- |
| Python       | Core programming language |
| Django       | Backend web framework     |
| Scikit-learn | Machine learning          |
| Pandas       | Data processing           |
| Joblib       | Model and scaler loading  |
| SQLite       | Application database      |
| HTML5 & CSS3 | Frontend development      |
| JavaScript   | Frontend interactions     |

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
├── selected_model.joblib     # Trained ML model
├── scaler.joblib             # Feature scaling object
├── manage.py                 # Django management script
├── requirements.txt          # Project dependencies
├── README.md                 # Project documentation
└── .gitignore
```

## ⚙️ Installation and Setup

Follow the instructions below to run the project locally.

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/REAGANreya/Customer_Subscription_Django.git
```

### 2️⃣ Navigate into the Project

```bash
cd Customer_Subscription_Django
```

### 3️⃣ Create a Virtual Environment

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

### 4️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 5️⃣ Apply Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6️⃣ Run the Development Server

```bash
python manage.py runserver
```

### 7️⃣ Access the Application

Open your browser and visit:

[**http://127.0.0.1:8000/**](http://127.0.0.1:8000/)

## 🔬 How the Prediction Works

```text
Customer Information
        │
        ▼
Input Validation
        │
        ▼
Pandas DataFrame
        │
        ▼
StandardScaler
        │
        ▼
Logistic Regression Model
        │
        ▼
Subscription Prediction
        │
        ▼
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

\<p align="center">
&#x20; \<strong>YABIRAKU REAGAN\</strong>\<br/>
&#x20; Data Science Management & Analytics Student\<br/>
&#x20; Uganda Institute of Information and Communications Technology (UICT)
\</p>

\<p align="center">
&#x20; \<a href="[https://github.com/REAGANreya](https://github.com/REAGANreya)">
&#x20;   \<img src="[https://img.shields.io/badge/GitHub-REAGANreya-181717?style=for-the-badge&logo=github](https://img.shields.io/badge/GitHub-REAGANreya-181717?style=for-the-badge\&logo=github)" />
&#x20; \</a>
&#x20; \<a href="[https://www.linkedin.com/in/yabiraku-reagan-1062b0438/](https://www.linkedin.com/in/yabiraku-reagan-1062b0438/)">
&#x20;   \<img src="[https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge\&logo=linkedin)" />
&#x20; \</a>
\</p>

---

\<p align="center">
&#x20; \<strong>Built with Python, Django and Machine Learning.\</strong>\<br/>
&#x20; Turning customer data into meaningful predictions. 🚀
\</p>
