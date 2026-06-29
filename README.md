# 🔧 Predictive Maintenance Dashboard

A Machine Learning web application that predicts industrial machine failures using a **Random Forest Classifier** and an interactive **Streamlit Dashboard**.

---

## 🚀 Live Demo

> *(Add your Streamlit link here after deployment)*

```
https://your-app-name.streamlit.app
```

---

## 💻 GitHub Repository

> *(Replace with your GitHub repository URL)*

```
https://github.com/SivaJayakrishna/predictive-maintenance-project
```

---

# 📌 Project Overview

Unexpected machine failures can lead to:

- Production downtime
- Increased maintenance costs
- Equipment damage
- Reduced operational efficiency

This project uses Machine Learning to predict whether a machine is likely to fail based on its operating conditions.

The application provides an interactive dashboard where users can enter machine parameters and instantly receive:

- Failure prediction
- Failure probability
- Risk level
- Machine status

---

# 🎯 Objectives

- Build a complete Machine Learning project
- Perform Exploratory Data Analysis (EDA)
- Apply Feature Engineering
- Compare multiple Machine Learning models
- Deploy the final model using Streamlit
- Create a professional portfolio project

---

# 📊 Dataset

**AI4I 2020 Predictive Maintenance Dataset**

The dataset contains **10,000 industrial machine records** collected from simulated production environments.

### Features

| Feature | Description |
|----------|-------------|
| Machine Type | Low / Medium / High |
| Air Temperature | Ambient temperature |
| Process Temperature | Machine process temperature |
| Rotational Speed | RPM |
| Torque | Torque generated |
| Tool Wear | Tool usage time |
| Temperature Difference | Engineered Feature |

### Target

Machine Failure

- 0 → No Failure
- 1 → Failure

---

# 🛠 Technologies Used

- Python
- Pandas
- NumPy
- Scikit-Learn
- Matplotlib
- Seaborn
- Streamlit
- Joblib
- Git
- GitHub

---

# 🧠 Machine Learning Workflow

```

Dataset

↓

Data Cleaning

↓

Exploratory Data Analysis

↓

Feature Engineering

↓

Train/Test Split

↓

Model Training

↓

Model Evaluation

↓

Model Selection

↓

Model Deployment

```

---

# 🤖 Models Used

### Logistic Regression

- Accuracy: **96.85%**

---

### Random Forest Classifier

- Accuracy: **98.85%**
- Precision: **90.91%**
- Recall: **73.53%**
- F1 Score: **81.30%**

✅ Selected as the final deployment model.

---

# 📷 Application Screenshots

## Home Page

![Home](images/home.png)

---

## Prediction

![Prediction](images/prediction.png)

---

## Model Information

![Model](images/model.png)

---

## About Project

![About](images/about.png)

---

## 📂 Project Structure

```text
predictive-maintenance-project/
│
├── app/
│   └── streamlit_app.py
│
├── models/
│   ├── random_forest_model.pkl
│   └── feature_columns.pkl
│
├── notebooks/
│
├── images/
│
├── README.md
├── requirements.txt
├── .gitignore
```

---
# ✨ Features

- Interactive Streamlit dashboard
- Predicts industrial machine failures
- Calculates machine failure probability
- Displays risk level (Low / Medium / High)
- Uses a trained Random Forest Classifier
- Responsive two-column user interface
- Model performance metrics
- Project information and workflow tabs
- Clean and beginner-friendly interface

---

# ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/SivaJayakrishna/predictive-maintenance-project.git
```

Move into the project directory:

```bash
cd predictive-maintenance-project
```

Install the required libraries:

```bash
pip install -r requirements.txt
```

---

# ▶️ Running the Application

Start the Streamlit application:

```bash
streamlit run app/streamlit_app.py
```

The application will open automatically in your default browser.

---

# 📈 Results

The Random Forest Classifier achieved the following performance:

| Metric | Value |
|---------|-------|
| Accuracy | 98.85% |
| Precision | 90.91% |
| Recall | 73.53% |
| F1 Score | 81.30% |

The model successfully predicts machine failures based on operating conditions and provides an estimated probability of failure.

---

# 📊 Feature Engineering

To improve model performance, a new feature was created:

- **Temperature Difference = Process Temperature − Air Temperature**

This engineered feature helps the model better capture abnormal operating conditions.

---

# 🌐 Future Improvements

Possible enhancements for future versions include:

- User authentication
- Prediction history
- Download prediction reports
- Interactive feature importance charts
- Docker deployment
- Cloud deployment using AWS or Azure
- Real-time sensor integration
- REST API using FastAPI

---

# 📚 Skills Demonstrated

This project demonstrates practical knowledge of:

- Python Programming
- Data Cleaning
- Exploratory Data Analysis (EDA)
- Feature Engineering
- Data Visualization
- Machine Learning
- Classification
- Model Evaluation
- Model Deployment
- Streamlit
- Git & GitHub

---

# 👨‍💻 Author

**Siva Jayakrishna**

Mechanical Engineering Graduate transitioning into Data Science and Machine Learning.

### Connect with me

- GitHub: https://github.com/SivaJayakrishna
- LinkedIn: https://www.linkedin.com/in/siva-jayakrishna-b93b70286/


---
