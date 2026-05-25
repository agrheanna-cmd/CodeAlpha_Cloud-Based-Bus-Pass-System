# Cloud-Based Bus Pass System - CodeAlpha Task 3

## Overview
An online bus pass booking system built with Flask and deployed on the cloud.

## Features
- Online ticket booking system hosted on the cloud
- Prevention of duplicate bookings (ticket loss/theft prevention)
- Unique booking ID for every pass
- Handles high traffic via cloud deployment on Render
- Dynamically provisioned servers via Render's auto-scaling
- Scalable SQLite database (upgradeable to PostgreSQL for production)
- Seamless booking experience with real-time validation

## Tech Stack
- Python + Flask (Backend)
- SQLAlchemy (Database)
- SQLite (Storage)
- Gunicorn (Production Server)
- Render (Cloud Hosting)

## How to Run Locally
pip install -r requirements.txt
python app.py

## Cloud Deployment
Deployed on Render.com for scalability and reliability.