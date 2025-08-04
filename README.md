# 🎬 Movie Ratings Dashboard

This project is a data visualization dashboard built using Python. It helps in analyzing movie ratings, genres, and viewer preferences through simple visualizations.

---

## 📌 Problem Statement

Visualize movie ratings and identify top performers by genre.

---

## 📊 Features

- *Table View*: Movie name and rating
- *Bar Chart*: Average rating per genre
- *Pie Chart*: Movie count by genre
- *Top 5 Movies*: Highest-rated movies across genres

---

## 🧾 Input Dataset

The dataset contains the following columns:

- MovieID: Unique identifier for each movie  
- Title: Name of the movie  
- Genre: Genre of the movie (e.g., Action, Romance, Sci-Fi)  
- Rating: Average viewer rating  
- Reviews: Number of reviews  

---

## 🧹 Data Cleaning Steps

1. Loaded CSV using pandas
2. Checked for missing values using .isnull().sum()
3. Dropped rows with missing data using .dropna()
4. Verified data types with .info()

---

## 🚀 How to Run the Project

### 🖥 Requirements:

- Python 3.x
- pandas
- matplotlib
- seaborn

### 📦 Install Required Libraries:
bash
pip install pandas matplotlib seaborn


### ▶ Run the Script:
1. Make sure your movie.csv file is in the same folder as the script.
2. Open terminal or command prompt.
3. Run the script:

bash
python movie_dashboard.py


✅ This will display:
- Data summary
- Cleaned data shape
- Bar chart (Average rating per genre)
- Pie chart (Movie count by genre)
- Top 5 highest-rated movies

---

## 📈 Visualizations

- *Bar Chart*: Average ratings by genre  
- *Pie Chart*: Distribution of movies across genres  
- *Top 5 Table*: Highest-rated movies  

---

## 🛠 Technologies Used

- Python
- Pandas
- Matplotlib
- Seaborn
- Jupyter Notebook / VS Code

---

## 📂 Folder Structure


├── movies.csv
├── movie_dashboard.py
├── Movie_Ratings_Dashboard_Khushi.pptx
├── movie_dashboard_app.py
└── README.md


---

## 🧠 Learning Outcomes

- Data cleaning using Pandas
- Basic plotting using Matplotlib & Seaborn
- Reading and working with CSV files
- Creating professional dashboards and reports

---

## 👩‍🎓 Author

*Khushi Kumari*  
IIT Patna, Computer Science and Data Analytics Student