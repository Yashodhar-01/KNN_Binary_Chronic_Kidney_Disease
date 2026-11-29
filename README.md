# 🩺 Chronic Kidney Disease Prediction Using KNN Classification

## 📌 Project Overview

This project is a Machine Learning-based web application designed to predict Chronic Kidney Disease (CKD) using the **K-Nearest Neighbors (KNN) Classification Algorithm**.

The system takes 24 health-related input features, including patient age, blood pressure, blood test results, urine test results, and medical history. Based on these inputs, the trained KNN model predicts whether the patient belongs to the CKD or Not CKD category.

The application is developed using Python, Scikit-learn, Flask, HTML, and CSS.

## 🎯 Project Objectives

- Build a machine learning model to classify Chronic Kidney Disease.
- Understand and implement the KNN classification algorithm.
- Perform data preprocessing and categorical encoding.
- Handle numerical and categorical health-related features.
- Develop a Flask-based web application for user interaction.
- Integrate the trained machine learning model with an HTML frontend.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pandas | Data manipulation and preprocessing |
| NumPy | Numerical operations |
| Scikit-learn | Machine learning and model training |
| KNN | Classification algorithm |
| Pickle | Saving and loading the trained model |
| Flask | Backend web framework |
| HTML | Webpage structure |
| CSS | Frontend styling |
| Jupyter Notebook / Google Colab | Model development |

## 📂 Dataset Information

The project uses a **Chronic Kidney Disease dataset** containing patient medical information.

The dataset consists of 24 input features and one target column.

### Dataset Features

#### 1. Basic Information

| Feature | Description |
|---|---|
| age | Patient's age |
| bp | Blood pressure |
| sg | Specific gravity of urine |
| al | Albumin level |
| su | Sugar level |

#### 2. Urine Test Results

| Feature | Description |
|---|---|
| rbc | Red blood cells |
| pc | Pus cells |
| pcc | Pus cell clumps |
| ba | Bacteria |

#### 3. Blood Test Results

| Feature | Description |
|---|---|
| bgr | Blood glucose random |
| bu | Blood urea |
| sc | Serum creatinine |
| sod | Sodium |
| pot | Potassium |
| hemo | Hemoglobin |
| pcv | Packed cell volume |
| wc | White blood cell count |
| rc | Red blood cell count |

#### 4. Medical History and Symptoms

| Feature | Description |
|---|---|
| htn | Hypertension |
| dm | Diabetes mellitus |
| cad | Coronary artery disease |
| appet | Appetite |
| pe | Pedal edema |
| ane | Anemia |

### Target Variable

The target column is `classification`.

| Value | Meaning |
|---|---|
| 1 | Chronic Kidney Disease (CKD) |
| 0 | No Chronic Kidney Disease (Not CKD) |

## 🔄 Data Preprocessing

Categorical columns are converted into numerical values before training the KNN model.

### Categorical Encoding

| Column | Original Value | Encoded Value |
|---|---|---|
| appet | good | 0 |
| appet | poor | 1 |
| classification | ckd | 1 |
| classification | notckd | 0 |
| rbc, pc | normal | 0 |
| rbc, pc | abnormal | 1 |
| pcc, ba | present | 1 |
| pcc, ba | notpresent | 0 |
| htn, dm, cad, pe, ane | yes | 1 |
| htn, dm, cad, pe, ane | no | 0 |

### Preprocessing Steps

1. Load the CKD dataset using Pandas.
2. Inspect the dataset and identify missing values.
3. Convert categorical columns into numerical values.
4. Separate independent variables (X) and dependent variable (y).
5. Split the dataset into training and testing sets.
6. Apply feature scaling if used in model training.
7. Train the KNN classification model.
8. Evaluate the model performance.
9. Save the trained model using Pickle.

## 🤖 Machine Learning Algorithm – KNN

K-Nearest Neighbors (KNN) is a supervised machine learning algorithm used for classification and regression problems.

In this project, KNN is used to classify patients into two categories:

- CKD
- Not CKD

### How KNN Works

1. The model receives patient health information.
2. It calculates the distance between the new input and training data points.
3. It identifies the K nearest neighbors.
4. It determines the majority class among those neighbors.
5. It returns the predicted classification.

## 🌐 Web Application

The trained KNN model is integrated with a Flask web application.

### Frontend

The HTML and CSS interface allows users to enter 24 patient health parameters.

The form is divided into four sections:

- Basic Information
- Urine Test Results
- Blood Test Results
- Medical History and Symptoms

### Backend

The Flask application:

1. Receives user input through an HTML form.
2. Converts numeric inputs into appropriate data types.
3. Applies the same categorical mappings used during model training.
4. Arranges the 24 features in the correct order.
5. Passes the input to the trained KNN model.
6. Displays the prediction result on the webpage.

### Prediction Output

The application produces one of two results:

- **CKD:** Patient is classified as having Chronic Kidney Disease.
- **Not CKD:** Patient is classified as not having Chronic Kidney Disease.

## 📁 Project Structure

```text
CKD_Prediction/
│
├── app.py
│
├── KNN_CKD_Model.pkl
│
├── templates/
│   └── index.html
│
├── dataset/
│   └── kidney_disease.csv
│
├── KNN_CKD_Dataset.ipynb
│
└── README.md
```

*Note: The dataset and notebook filenames above are examples. Use your actual filenames in the repository.*

## ⚙️ Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/your-username/CKD-Prediction-KNN.git
```

### Step 2: Navigate to the Project Folder

```bash
cd CKD-Prediction-KNN
```

### Step 3: Install Required Libraries

```bash
pip install flask pandas numpy scikit-learn
```

### Step 4: Run the Flask Application

```bash
python app.py
```

### Step 5: Open in Browser

Visit:

```text
http://127.0.0.1:5000/
```

Enter the required patient information and click **Predict Kidney Disease** to view the model's output.

## 📊 Model Evaluation

The model can be evaluated using the following performance metrics:

- Accuracy
- Precision
- Recall
- F1-Score
- Confusion Matrix

These metrics help measure how effectively the KNN classifier distinguishes between CKD and Not CKD cases.

**Note:** Add your actual accuracy, classification report, confusion matrix, and selected K value here after evaluating your final trained model. Do not report assumed performance values.

## 🚀 Key Features

- KNN-based binary classification.
- 24 health-related input features.
- Numerical encoding of categorical variables.
- Flask-based web interface.
- User-friendly input form.
- Real-time prediction through the web application.
- Model persistence using Pickle.

## 🔮 Future Enhancements

- Compare KNN with Random Forest, Decision Tree, and Logistic Regression.
- Improve model performance through hyperparameter tuning.
- Add graphical data visualizations.
- Improve missing-value handling.
- Deploy the application using a cloud hosting platform.
- Add prediction confidence information where appropriately calibrated.

## 📚 Learning Outcomes

Through this project, I gained practical experience in:

- Machine learning classification.
- KNN algorithm implementation.
- Data cleaning and preprocessing.
- Categorical feature encoding.
- Model training and evaluation.
- Flask application development.
- Integrating a machine learning model with a web interface.

## 👨‍💻 Author

**Korra Yashodhar**

LinkedIn: www.linkedin.com/in/korra-yashodhar


## 📜 Disclaimer

This project is developed strictly for educational and learning purposes. It is not a clinically validated medical diagnostic tool. Predictions generated by the model should not be used for medical decisions. Always consult qualified healthcare professionals for diagnosis and treatment.

---

⭐ If you find this project useful, consider giving the repository a star!
