# 🎬 Movie Recommendation System

A simple content-based movie recommendation system built with Python and Streamlit. It recommends movies based on similarity between genres using machine learning techniques.

---

## 🚀 Live Demo

(Coming soon after deployment)


![Movie Recommender Snapshot](assets/movie-recommender.png)

---

## 📌 Project Overview

This project demonstrates a **content-based recommendation system** using movie metadata.

It uses cosine similarity to find and recommend movies with similar genres.

### Users can:

* Select a movie from a dropdown
* Get a list of recommended similar movies
* View results instantly through a simple Streamlit web app

---

## 🧠 How It Works

1. Movie dataset is loaded using Pandas
2. Genres are converted into numerical vectors using CountVectorizer
3. Cosine similarity is computed between all movies
4. The system returns the most similar movies based on the selected title

---

## 🛠️ Tech Stack

* Python
* Pandas
* NumPy
* Scikit-learn
* Streamlit

---

## 📁 Project Structure

```
movie-recommender/
│
├── data/
│   └── movies.csv
│
├── src/
│   ├── recommender.py   # ML logic
│   └── app.py           # Streamlit UI
│
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/your-username/movie-recommender.git
cd movie-recommender
```

### 2. Create virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Project

### Start Streamlit App

```bash
streamlit run src/app.py
```

Then open:

```
http://localhost:8501
```

---

## 📊 Example

If you select:

```
Toy Story (1995)
```

The system will recommend:

* Antz (1998)

* Toy Story 2 (1999)

* Adventures of Rocky and Bullwinkle, The (2000)

* Emperor's New Groove, The (2000)

* Monsters, Inc. (2001)

---

## 🧠 Key Concepts Learned

* Content-based recommendation systems
* Feature extraction from text data
* Cosine similarity
* Basic ML workflow
* Building interactive ML apps with Streamlit

---

## 📌 Future Improvements

* Upgrade to TF-IDF vectorization
* Add movie posters and metadata
* Improve recommendation accuracy with NLP techniques
* Deploy on Streamlit Cloud or Render
* Add search and filtering functionality

---

## 👨‍💻 Author

Built by [Your Name]

GitHub: [https://github.com/i-am-Shekinah](https://github.com/i-am-Shekinah)
Portfolio: [https://shekinahcodes.vercel.app/](https://shekinahcodes.vercel.app/)

---

## 📜 License

This project is open-source and available under the MIT License.

