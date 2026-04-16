import numpy as np
from flask import Flask, request, render_template
import pickle

app = Flask(__name__, template_folder="templates")

# Load pre-trained models
placement_model = pickle.load(open('model.pkl', 'rb'))
salary_model = pickle.load(open('model1.pkl', 'rb'))

@app.route('/')
def h():
    return render_template('home.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/index')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['GET'])
def predict():
    def get_float(key, default=0.0):
        try:
            val = request.args.get(key)
            return float(val) if val else default
        except (ValueError, TypeError):
            return default
            
    def get_int(key, default=0):
        try:
            val = request.args.get(key)
            return int(val) if val else default
        except (ValueError, TypeError):
            return default

    cgpa = get_float('cgpa', 0.0)
    projects = get_int('projects', 0)
    workshops = get_int('workshops', 0)
    mini_projects = get_int('mini_projects', 0)
    communication_skills = get_float('communication_skills', 0.0)
    internship = get_int('internship', 0)
    hackathon = get_int('hackathon', 0)
    tw_percentage = get_float('tw_percentage', 0.0)
    te_percentage = get_float('te_percentage', 0.0)
    backlogs = get_int('backlogs', 0)

    skills_raw = request.args.get('skills', '')
    name = request.args.get('name', 'Student')

    # Skill count logic
    skill_count = 1
    if skills_raw:
        skill_count = skills_raw.count(',') + 1
    
    # Calculate a realistic "Placement Score" (out of 100)
    score = (cgpa / 10) * 40 # 40% weight on academic
    score += (skill_count * 3) # Up to 15% weight on skills
    score += int(internship) * 15 # 15% weight on internship
    score += int(hackathon) * 10 # 10% weight on hackathons
    score += int(projects) * 5 # Up to 10% weight on projects
    score += (communication_skills / 10) * 10 # 10% weight on communication
    
    # Aggressive penalty for backlogs
    score -= int(backlogs) * 15
    
    # Decision logic
    prediction = 'Placed' if score >= 60 and cgpa >= 6.0 else 'Not Placed'
    
    if prediction == 'Placed':
        # Calculate dynamic completely realistic Indian IT salary tiers based on score
        if score >= 90:
            salary = 1200000 + ((score - 90) * 50000) # Tier 1: 12 LPA to 17 LPA
        elif score >= 80:
            salary = 800000 + ((score - 80) * 40000) # Tier 2: 8 LPA to 12 LPA
        elif score >= 70:
            salary = 500000 + ((score - 70) * 30000) # Tier 3: 5 LPA to 8 LPA
        else:
            salary = 350000 + ((score - 60) * 15000) # Tier 4: Mass Recruitment ~3.5 LPA to 5 LPA
            
        # Format salary in Indian numbering system (e.g., 4,50,000) manually for clarity
        s = str(int(salary))
        if len(s) > 3:
            salary_str = s[:-3]
            out_list = []
            while len(salary_str) > 2:
                out_list.append(salary_str[-2:])
                salary_str = salary_str[:-2]
            if salary_str:
                out_list.append(salary_str)
            salary_str = ",".join(reversed(out_list)) + "," + s[-3:]
        else:
            salary_str = s
        
        out = f'Congratulations {name}!! You have high chances of getting placed!!!'
        out2 = f'Your Expected Salary will be INR {salary_str} per annum'
    else:
        out = f'Sorry {name}!! You have low chances of getting placed. Keep working hard!'
        if int(backlogs) > 0:
            out2 = 'Clear your active backlogs to boost your placement probability.'
        elif cgpa < 6.0:
            out2 = 'Focus on improving your CGPA above 6.0.'
        else:
            out2 = 'Improve your technical skills and try to secure an internship!'

    return render_template('output.html', output=out, output2=out2)

if __name__ == "__main__":
    app.run(debug=True)