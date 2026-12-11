
# python-projects-1-

Calculator and Greeting Bot

## Projects

### 1. Calculator
A simple Python calculator that performs addition, subtraction, multiplication, and division using if-else statements.

### 2. Greeting Bot
A Python program that asks the user's name and displays a welcome message using f-strings.

## Technologies Used
- Python
- Git
- GitHub
### Day 1 – Calculator and Greeting Bot
- Developed a simple calculator.
- Created a greeting bot.
- Practiced basic Python programming.

### Day 2 – Python Concepts and Implementation

#### Python Topics Practiced
1. Loops – for, range(), while, break, continue
2. Lists – indexing, slicing, append(), remove(), sort()
3. Dictionaries – key-value pairs, get(), items(), update()
4. Tuples and Sets
5. String Methods – lower(), strip(), split(), join(), replace(), in
6. Functions – parameters, default values, return
7. List of Dictionaries
8. List and Dictionary Comprehensions
9. Built-in Functions – len(), sum(), min(), max(), sorted(), enumerate(), zip()

#### Implementation
- Built a console chatbot that runs until the user types `bye`.
- Used a dictionary to match keywords with replies.
- Stored conversation history as a list of dictionaries.
- Created a student marks function to calculate average, highest, and lowest marks.

### Technologies Used
- Python
- Visual Studio Code
- Git and GitHub

## Day 3 - Python Advanced Basics

### Topics Practiced
1. Classes and Objects
2. Inheritance
3. Exception Handling
4. File Handling
5. JSON Files
6. CSV Files
7. Python Modules
8. pip and requirements.txt
9. Environment Variables
10. Type Hints

### Implementation Project
ChatBot with Chat History and Student CSV Summary

Features:
- Created a ChatBot class
- Added add_message() and get_reply() methods
- Saved chat history to chat_history.json
- Loaded previous chat history
- Handled missing chat history file
- Read student details from student.csv
- Printed student marks summary and average
- Stored bot name in .env file

### Technologies Used
- Python
- JSON
- CSV
- python-dotenv

### Run the Project
python chatbot_implementation.py

## Day 4: NumPy and Pandas

### Topics Covered
1. Jupyter Notebook and Google Colab basics
2. NumPy arrays: creation, shape, indexing, and slicing
3. Vectorised operations and broadcasting
4. NumPy statistics: mean, median, standard deviation, minimum, and maximum
5. Pandas Series and DataFrame
6. Reading CSV and Excel files
7. Data inspection using `head()`, `info()`, and `describe()`
8. Filtering, sorting, and adding columns
9. GroupBy and aggregation
10. Handling missing values using `isnull()`, `fillna()`, and `dropna()`

### Implementation: Student Performance Data Analysis

- Loaded a public student performance CSV dataset using Pandas.
- Cleaned missing values.
- Added derived columns: `Total_Marks`, `Average_Marks`, and `Result`.
- Answered five questions using filtering and `groupby()`.
- Saved the cleaned dataset as a CSV file.

### Files
- `student_performance (1).ipynb` – Implementation notebook
- `clean.csv` – Cleaned dataset
# Day 5 – FastAPI Student API and Chatbot

## Overview
This project is developed as part of my 15-day Python internship.

It is a simple FastAPI application that provides student information from a CSV file and responds to user messages using a rule-based chatbot.

## Objectives
- Create a FastAPI application.
- Develop GET and POST API endpoints.
- Read student records from a CSV file.
- Retrieve student details using an ID.
- Filter student records using a query parameter.
- Integrate rule-based chatbot responses.

## Technologies Used
- Python
- FastAPI
- Uvicorn
- CSV
- Pydantic

## Project Structure
```text id="s7azw2"
python-projects-1-/
├── main.py
├── schemas.py
├── csv_reader.py
├── chatbot.py
├── chatbot_implementation.py
├── clean (1).csv
└── routers/
    └── students.py
```

## Installation
Install the required packages:

```bash id="z5p0zq"
pip install fastapi uvicorn
```

## Run the Application
Run the following command in the project directory:

```bash id="t7c5g3"
python -m uvicorn main:app --reload
```

The application runs at:

http://127.0.0.1:8000

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Returns Hello World |
| GET | `/health` | Checks API status |
| GET | `/students` | Returns student records |
| GET | `/students/{id}` | Returns student details by ID |
| GET | `/students?dept=CSE` | Filters students by department |
| POST | `/chat` | Returns a chatbot response |

## API Testing
FastAPI provides Swagger UI for testing the endpoints.

Open:

http://127.0.0.1:8000/docs

## Dataset
The project uses `clean (1).csv` to read student performance data.

The dataset contains:
- Gender
- Race/Ethnicity
- Parental level of education
- Math score
- Reading score
- Writing score
- Total marks
- Average marks
- Result

## Learning Outcomes
- Learned to build APIs using FastAPI.
- Practiced GET and POST methods.
- Used path parameters and query parameters.
- Read CSV files using Python.
- Created and tested API endpoints.
- Used Swagger UI for API testing.

## Internship
**Day 5 – Python Internship Task**
# Day 6 – FastAPI Advanced Concepts

## Overview
Day 6 focuses on advanced FastAPI concepts and API development.

## Topics Covered
1. Pydantic BaseModel
2. Field Validation
3. Response Model and Status Codes
4. HTTPException
5. APIRouter
6. Async and Sync Functions
7. Dependency Injection using Depends()
8. In-Memory Session Store
9. CORSMiddleware
10. Environment Settings using .env
### Chat History and Student API

Implemented a FastAPI application with the following features:

- Chat request and response models
- Chat API with session-based message history
- GET chat history API
- DELETE chat history API
- Student API
- Student marks validation (0–100)
- Separate chat and student routers
- CORS configuration
- Environment settings using .env

## Technologies Used
- Python
- FastAPI
- Pydantic
- Uvicorn
- python-dotenv

## Result
Successfully implemented and tested a FastAPI application with chat history management, student APIs, data validation, and separate routers.
# Day 7 – SQLite, SQLAlchemy and CRUD API

## Overview
Day 7 focuses on database operations, SQLite integration, SQLAlchemy ORM, FastAPI CRUD APIs, and API testing.

## Topics Covered
1. SQL Basics – CREATE, INSERT, SELECT, UPDATE, DELETE
2. SQLite Database using sqlite3
3. Parameterized SQL Queries
4. FastAPI CRUD Operations
5. SQLAlchemy ORM
6. Database Session Management using Depends()
7. API Testing using pytest and TestClient
8. Logging and Error Handling

## Mini Project – Notes CRUD API

Developed a Notes CRUD API using FastAPI and SQLite.

### Features
- Create a note
- Get all notes
- Get a note by ID
- Update a note
- Delete a note
- Store and retrieve chat messages
- Handle 404 Not Found errors
- Handle validation errors

## Testing
Used pytest and FastAPI TestClient to test the API.

Test Results:
- 8 test cases passed
- CRUD operations tested
- 404 error tested
- Validation error tested
- Message storage tested

## Technologies Used
- Python
- FastAPI
- SQLite
- SQLAlchemy
- pytest
- TestClient

## Learning Outcomes
- Learned SQL database operations.
- Connected SQLite with FastAPI.
- Practiced CRUD API development.
- Used SQLAlchemy ORM.
- Managed database sessions using Depends().
- Tested APIs using pytest and TestClient.
- Implemented error handling and logging.

## Internship
**Day 7 – Python Internship Task**
## Day 8 – Introduction to Machine Learning & Exploratory Data Analysis

### Topics Covered
- Introduction to AI, ML, and Deep Learning
- Types of Machine Learning: Supervised, Unsupervised, and Reinforcement Learning
- Machine Learning Workflow
- Data Visualization using Matplotlib
- Data Visualization using Seaborn
- Data Analysis: Distributions, Outliers, and Correlation
- Numerical and Categorical Features
- One-Hot Encoding and Feature Scaling

### Implementation
- `ai_ml_dl.py`
- `ml_types.py`
- `ml_workflow.py`
- `plots.py`
- `seaborn_demo.py`
- `data_analysis.py`
- `feature_types.py`
- `encoding_scaling.py`
- `eda.ipynb`

### EDA Project
Performed Exploratory Data Analysis on the Iris dataset using Python, Pandas, Matplotlib, and Seaborn.

**Visualizations:**
- Species Count Bar Chart
- Sepal Length Histogram
- Petal Length Boxplot
- Petal Length vs Petal Width Scatter Plot
- Correlation Heatmap

**Analysis:**
- Dataset information and missing values
- Correlation table
- Prediction features and target variable

**Dataset:** Iris Dataset (150 records, 5 columns)
# Day 9 – Machine Learning Regression

## Topics Covered
1. Features (X) and Target (y)
2. Train/Test Split
3. Linear Regression
4. Model Training using fit() and predict()
5. Polynomial Regression
6. Evaluation Metrics – MAE, MSE, RMSE and R-squared
7. Overfitting and Underfitting
8. Baseline Model Comparison

## Implementation – Student Final Score Prediction

### Objective
To train a regression model to predict student final scores using study hours and attendance.

### Features
- Hours Studied
- Attendance

### Target
- Final Score

### Algorithm
- Linear Regression

### Evaluation Results

| Metric | Regression Model | Baseline |
|---|---:|---:|
| MAE | 3.07 | 26.92 |
| RMSE | 3.47 | 27.39 |
| R-squared | 0.9793 | - |

### Visualization
Actual vs Predicted scatter plot.

### Result
Successfully trained a regression model to predict student final scores, evaluated it using MAE, RMSE and R-squared, compared it with a mean baseline, and visualized actual vs predicted values.

## Files Created
- features_target.py
- train_test_split.py
- linear_regression.py
- fit_predict.py
- polynomial_regression.py
- model_metrics.py
- overfitting_underfitting.py
- baseline_comparison.py
- regression_implementation.py
## Day 10 – Classification

### Topics Covered
- Classification problems
- Logistic Regression
- Decision Tree
- Random Forest
- K-Nearest Neighbours (KNN)
- Confusion Matrix
- Accuracy, Precision, Recall and F1-score
- Imbalanced Data
- Cross-Validation
- Hyperparameter Tuning using GridSearchCV

### Implementation
Trained and compared three classification models using the Iris dataset:
1. Logistic Regression
2. Decision Tree
3. Random Forest

### Model Comparison

| Model | Accuracy | Precision | Recall | F1-score |
|---|---:|---:|---:|---:|
| Logistic Regression | 0.933 | 0.933 | 0.933 | 0.933 |
| Decision Tree | 0.933 | 0.933 | 0.933 | 0.933 |
| Random Forest | 0.900 | 0.902 | 0.900 | 0.900 |

### Best Model
Logistic Regression

### Confusion Matrix
```text
[[10  0  0]
 [ 0  9  1]
 [ 0  1  9]]
## Day 11 – ML Pipeline and FastAPI Deployment

### Topics Covered
- K-Means Clustering and Elbow Method
- StandardScaler
- Scikit-learn Pipeline
- Model Saving and Loading using Joblib
- FastAPI Model Deployment
- Pydantic Input Validation
- POST /predict Endpoint
- Model Versioning

### Implementation
- Trained Logistic Regression using the Iris dataset.
- Created a Pipeline using StandardScaler and Logistic Regression.
- Saved the trained model as `model.joblib`.
- Created FastAPI POST `/predict` endpoint.
- Added input validation using Pydantic.
- Returned prediction, flower name, confidence, and model version in JSON.
- Tested the API using Swagger UI.

### Result
Successfully trained and deployed a Machine Learning model using FastAPI with input validation and prediction confidence.
## Day 12 – Natural Language Processing (NLP)

### Topics Covered
- Text Cleaning and Tokenization
- Bag of Words and TF-IDF
- Naive Bayes and Logistic Regression
- Sentiment Analysis and Spam Detection
- Text Classification Evaluation
- Word Embeddings and Transformers

### Implementation: SMS Spam Classification API
- Used the SMS Spam Collection dataset.
- Built a TF-IDF + Multinomial Naive Bayes classifier.
- Dataset contains 5,572 SMS messages.
- Accuracy: 96.1%
- Precision: 1.0
- Recall: 0.705
- Saved the trained model using Joblib.
- Created a FastAPI POST /classify-text endpoint.
- Added Spam, Normal, and Complaint message tagging.
- Tested the API using Swagger UI.
## Day 13 – Large Language Models (LLMs)

### Topics Covered
- Introduction to Large Language Models
- Gemini API Integration using Python
- System Prompts and Conversation History
- Prompt Engineering
- Streaming Responses
- API Error Handling
- Responsible AI

### Implementation
- Integrated Google Gemini API with FastAPI.
- Stored API key securely using a .env file.
- Stored chat messages in SQLite database.
- Used the last 10 messages as conversation history.
- Created POST /chat and POST /chat/stream endpoints.
- Added rule-based fallback.
- Created an HTML and JavaScript chat interface.
## Day 14 – Retrieval-Augmented Generation (RAG)

### Topics Covered
- Understanding LLM knowledge cut-off and hallucination.
- RAG workflow: Documents → Chunks → Retrieval → Prompt → Answer.
- Loading TXT, PDF and Markdown documents.
- Document chunking and keyword retrieval.
- Semantic search using Gemini embeddings.
- Cosine similarity and in-memory vector store.
- Grounded prompts with source references.
- Prompt injection awareness.
- Integrating Machine Learning and Gemini LLM using FastAPI.

### Mini Project – Document Q&A Chatbot
- Created a chatbot using 5 college documents.
- Split documents into chunks and generated embeddings.
- Retrieved the top 3 relevant chunks for each question.
- Generated answers using Gemini LLM.
- Displayed source filenames with answers.
- Returned "Not found" when relevant information was unavailable.

### Result
Successfully implemented RAG concepts and developed a Document Q&A chatbot using Gemini LLM with source-based answers.
## Day 15 – AI Student Assistant

Built an AI-powered application combining a RAG chatbot and an Iris ML prediction API using FastAPI.

### Features
- Chat with college documents using Gemini and RAG.
- Answers include source document names.
- Iris flower prediction with confidence score.
- SQLite chat history that persists after server restart.
- Browser-based chat interface.
- FastAPI endpoints: `/health`, `/chat`, `/predict`, `/history`.
- Automated tests: 4 passed.

### Run
```bash
python -m uvicorn main:app --reload --app-dir "Day 15" --port 8008