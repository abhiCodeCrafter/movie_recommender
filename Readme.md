# 🎬  Interactive Movie Recommender

it is a fun and interactive Streamlit app that helps you:

* Explore IMDb movie ratings with visualizations
* Discover top 5 movies similar to your favorite, based on genre

It’s designed to be **simple, friendly, and portfolio-ready**.

---

## **Features**

1. **Visualizations of Movie Ratings**

   * Histogram showing distribution of all IMDb ratings
   * Boxplot showing ratings across different genres

2. **Content-Based Movie Recommendations**

   * Type or select a movie from the list
   * Get 5 recommendations based on genre similarity

3. **User-Friendly Interface**

   * Streamlit app with clear messages
   * Casual, human-style instructions for easy use

---

## **Getting Started**

### **Requirements**

* Python 3.8+
* Libraries: `pandas`, `numpy`, `scikit-learn`, `streamlit`, `matplotlib`, `seaborn`

You can install dependencies with:

```bash
pip install pandas numpy scikit-learn streamlit matplotlib seaborn
```

### **Setup**

1. Clone or download this repository.
2. Make sure `IMDb.csv` is in the same folder as `movie_recommender.py`.
3. Open terminal/command prompt in the folder.
4. Run the app:

```bash
streamlit run movie_recommender.py
```

5. Your browser will open the app. Explore ratings and get movie recommendations!

---

## **How to Use**

1. **Visualizations**: Scroll to see the histogram of ratings and the boxplot by genre.
2. **Movie Recommendations**:

   * Type a movie title exactly as it appears in the dataset **or** select from the dropdown (if implemented).
   * Press Enter or click outside the input box.
   * See top 5 recommended movies below.

---

## **Project Structure**

```
movie-recommender/
│
├─ movie_recommender.py       # Main Streamlit app
├─ IMDb.csv                   # Dataset of top 1000 IMDb movies
├─ README.md                  # Project description
└─ requirements.txt           # Python packages
```

---

## **Notes**

* All processing is done locally; no data is sent online.
* Works best with the dataset provided (`IMDb.csv`).
* Ratings and recommendations are based purely on genres.

---

## **Contributors**

* **Abhishek Shukla(codecrafter)** – Developed and designed the app

---

💡 **Tip:** This app is a great example of **learning by building** — combining Python, data visualization, ML concepts, and interactive web app development.
