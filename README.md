# 📡 Sonar Rock vs Mine Prediction

A Machine Learning project that classifies sonar signals as either **Rock (R)** or **Mine (M)** using Support Vector Machine (SVM).

## 🚀 Project Overview

This project uses sonar signal data to predict whether an underwater object is a rock or a mine.

The trained machine learning model is integrated into a Streamlit web application for interactive predictions.

## 🧠 Machine Learning Model

- Algorithm: Support Vector Machine (SVM)
- Kernel: RBF
- Best Parameters:
  - C = 20
  - Gamma = scale
- Cross-validation accuracy: 87.14%
- Test accuracy: 95.24%

*Note: Test accuracy is based on a small test set of 21 samples.*

## 📂 Project Structure

```text
ML_ROCK_VS_MINE/
├── app.py
├── Sonar_SVM_Model.pkl
├── sonar_data.csv
├── sonar_prediction.ipynb
└── README.md
```

## ⚙️ Installation

Install the required libraries:

```bash
pip install streamlit numpy pandas scikit-learn
```

## ▶️ Run the Application

```bash
py -m streamlit run app.py
```

Open the local URL displayed in your terminal.

## 🛠️ Technologies Used

- Python
- NumPy
- Pandas
- Scikit-learn
- Streamlit
- Jupyter Notebook

## 👨‍💻 Author

Abdul Rehman

---

⭐ If you find this project useful, feel free to explore the code and contribute!