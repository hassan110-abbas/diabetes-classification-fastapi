#!/usr/bin/env bash
set -e
BASE=http://127.0.0.1:8000
curl -i "$BASE/"
curl -i "$BASE/health"
curl -i "$BASE/model"
curl -i -X POST "$BASE/predict" -H "Content-Type: application/json" -d '{"age":57,"sex":1,"bmi":25.6,"systolic_bp":118,"diastolic_bp":87,"fasting_glucose":100,"hba1c":4.7,"fasting_insulin":22.1,"total_cholesterol":160,"hdl":51,"ldl":30,"triglycerides":107,"smoker":0,"physically_active":1,"family_history_diabetes":0}'
# Invalid BMI: expect HTTP 422
curl -i -X POST "$BASE/predict" -H "Content-Type: application/json" -d '{"age":57,"sex":1,"bmi":-2,"systolic_bp":118,"diastolic_bp":87,"fasting_glucose":100,"hba1c":4.7,"fasting_insulin":22.1,"total_cholesterol":160,"hdl":51,"ldl":30,"triglycerides":107,"smoker":0,"physically_active":1,"family_history_diabetes":0}'
# Missing family_history_diabetes: expect HTTP 422
curl -i -X POST "$BASE/predict" -H "Content-Type: application/json" -d '{"age":57,"sex":1,"bmi":25.6,"systolic_bp":118,"diastolic_bp":87,"fasting_glucose":100,"hba1c":4.7,"fasting_insulin":22.1,"total_cholesterol":160,"hdl":51,"ldl":30,"triglycerides":107,"smoker":0,"physically_active":1}'
