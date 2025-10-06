🎬 Netflix Data Analysis using Python
📘 Overview

This project performs Exploratory Data Analysis (EDA) on a Netflix dataset to discover interesting insights about movies and TV shows available on the platform.
It helps visualize patterns in content type, genres, countries, and release year trends to support data-driven recommendations for future content planning.

🧠 Objectives

Clean and preprocess Netflix dataset

Analyze movies vs TV shows

Identify top genres and popular content-producing countries

Visualize release year trends

Derive insights about Netflix Originals growth and audience preferences

🧰 Tools & Technologies Used
Tool / Library	Purpose
Python	Programming language
Pandas	Data cleaning and manipulation
NumPy	Numerical computations
Matplotlib	Data visualization
Seaborn	Advanced visualization and styling
📂 Dataset

Source: Kaggle - Netflix Movies and TV Shows Dataset

File Used: netflix_titles.csv

The dataset contains details such as title, type (Movie/TV Show), director, country, release year, rating, and genre.

⚙️ Setup Instructions
1️⃣ Clone the Repository
git clone https://github.com/your-username/Netflix-Data-Analysis.git

2️⃣ Navigate to Project Folder
cd Netflix-Data-Analysis

3️⃣ Install Required Libraries
pip install pandas numpy matplotlib seaborn

4️⃣ Run the Script
python netflix_analysis.py

📊 Analysis Performed

Movies vs TV Shows Count
→ Compared total number of movies and TV shows available on Netflix.

Top 10 Content-Producing Countries
→ Found countries contributing most titles to the platform.

Yearly Content Release Trend
→ Visualized growth of Netflix content over the years.

Top 10 Genres
→ Identified the most common genres based on Netflix titles.

📈 Sample Visualizations

Count of Movies vs TV Shows

Top 10 Countries with Most Titles

Trend of Content Release by Year

Most Popular Genres

(You can add screenshots of your graphs here if you want)

🔍 Key Insights

🎥 Movies dominate over TV Shows on Netflix.

🌍 USA, India, and UK produce the highest number of titles.

📅 Content production increased significantly after 2015.

🎭 Drama and Comedy are the most common genres.

📊 Netflix Originals have shown steady growth over time.

🧾 File Structure
Netflix-Data-Analysis/
│
├── netflix_analysis.py         # Main Python script
├── netflix_titles.csv          # Dataset (download from Kaggle)
├── README.md                   # Project documentation

🚀 Future Improvements

Add genre-wise analysis by country

Create interactive dashboard using Plotly or Power BI

Integrate Netflix API (if available) for real-time data

👨‍💻 Author

Manish Kumar Shukla
📧 manishkumarshukla583@gmail.com

🌐 GitHub: mkshuklaaa

🏁 Conclusion

This project demonstrates how simple Python libraries like Pandas, NumPy, Matplotlib, and Seaborn can turn raw Netflix data into powerful visual insights.
It’s an excellent starting point for anyone learning data analysis and visualization.
