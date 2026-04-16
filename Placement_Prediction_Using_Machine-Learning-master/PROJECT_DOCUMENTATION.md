# Project Documentation: Campus Placement & Salary Prediction

## 1. Introduction
This project aims to bridge the gap between academic preparation and professional recruitment. By leveraging Machine Learning techniques, specifically the **Random Forest** algorithm, the system predicts the likelihood of a student being placed in a campus recruitment drive and estimates their potential salary based on various academic and extracurricular parameters.

## 2. System Architecture
The application is built using a modern data science stack:
- **Frontend**: HTML5/CSS3 (Templates)
- **Backend**: Flask (Python Web Framework)
- **Machine Learning Core**: Scikit-Learn (Predictive Modeling)
- **Data Engineering**: Pandas & NumPy
- **Model Storage**: Pickle (Serialization)

## 3. Data Description & Preprocessing
The model uses two primary datasets (`Placement_Prediction_data.csv` and `Salary_prediction_data.csv`).

### Features Used (Inputs):
| Feature | Description |
| --- | --- |
| **CGPA** | Cumulative Grade Point Average |
| **Major Projects** | Number of significant projects completed |
| **Workshops** | Number of certifications or workshops attended |
| **Mini Projects** | Number of smaller development projects |
| **Skills** | Technical skills (comma-separated, counted by the system) |
| **Comm. Skill Rating** | Rating of communication proficiency |
| **Internship** | Whether the student has industry experience (Yes/No) |
| **Hackathon** | Participation in competitive coding events (Yes/No) |
| **12th Percentage** | Senior Secondary Academic performance |
| **10th Percentage** | Secondary Academic performance |
| **Backlogs** | Number of active or past backlogs |

### Preprocessing Steps:
1. **Handling Missing Values**: All null values are filled with 0 or appropriate defaults.
2. **Label Encoding**: Categorical variables like `Internship`, `Hackathon`, and `PlacementStatus` are converted to numerical formats.
3. **Feature count**: The system automatically parses the comma-separated "Skills" input to determine the total number of specialized skills.

## 4. Machine Learning Models
### Placement Prediction
- **Algorithm**: Random Forest Classifier
- **Criterion**: Entropy
- **Estimators**: 100
- **Logic**: Classifies the student as either "Placed" or "Not Placed".

### Salary Prediction
- **Algorithm**: Random Forest Classifier (Treated as a multi-class classification or regression)
- **Logic**: Predicts the annual CTC (Salary) based on all above features + the status from the Placement Model.

## 5. Deployment (Flask API)
The application exposes a web interface where a student can enter their details.
- **Route `/`**: Landing Page.
- **Route `/predict`**: Processes the GET request parameters, prepares the feature vector, and returns the result using the pre-trained models.

## 6. How to Run the Project
1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
2. **Train the Models** (Optional, models are pre-loaded):
   ```bash
   python Placement_Prediction.py
   python Salary_prediction.py
   ```
3. **Start the Application**:
   ```bash
   python app.py
   ```
4. **Access**: Open `http://127.0.0.1:5000` in your browser.
