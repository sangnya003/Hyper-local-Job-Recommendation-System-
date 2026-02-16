# Hyperlocal Job Recommender System for Semi-Skilled Workers

## Project Overview
This project is a machine learning-based web application that recommends nearby job opportunities based on user skills and location. The system focuses on providing hyperlocal job suggestions to semi-skilled workers to improve accessibility and job matching accuracy.

## Features
- Secure user registration and login
- Skill-based job matching using TF-IDF
- Cosine similarity for ranking relevant jobs
- Location-based filtering (within 120 km radius)
- Job application and feedback system

## Tech Stack
- Python
- Flask
- Pandas
- Scikit-learn
- SQLite
- HTML/CSS

## How It Works
1. Users enter their skills and location.
2. Skills are processed using TF-IDF vectorization.
3. Cosine similarity calculates job relevance.
4. Jobs are filtered based on nearby distance.
5. Top matching jobs are displayed to the user.

## Future Improvements
- Integration with live job APIs
- Resume parsing for automatic skill extraction
- Deployment on cloud platform

## Author
Sangnya Akamanchi
