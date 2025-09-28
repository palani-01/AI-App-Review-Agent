import pandas as pd
import numpy as np
import random
import os

# --- Configuration ---
NUM_REVIEWS = 20
OUTPUT_FILE = 'mock_reviews.csv'
random.seed(42) # for reproducibility

APP_NAMES = ['ZenFocus', 'SwiftTask', 'PixelArt Pro', 'AuraFit Tracker']

POSITIVE_REVIEWS = [
    "This app is a game-changer! The interface is clean, and it helps me stay productive. Worth every penny.",
    "Five stars! The best fitness tracker I've ever used. Syncs perfectly and the challenges are motivating.",
    "Fantastic piece of software. The developers clearly listen to feedback. Zero bugs and amazing new features.",
    "Incredible value for the premium subscription. My artwork has improved significantly thanks to the tools provided.",
    "Simple, fast, and reliable. Exactly what I needed to manage my daily to-do list without any distractions."
]

NEGATIVE_REVIEWS = [
    "Absolutely unusable after the last update. It crashes every time I try to save my progress.",
    "The free tier is useless. Way too many intrusive ads, and the pricing for premium is outrageous.",
    "Support is non-existent. I submitted a bug report a week ago and haven't heard a word.",
    "The most frustrating UX I've ever dealt with. Key features are buried behind confusing menus.",
    "Misleading subscription model. I was charged after the 'free trial' without any warning. Stay away."
]

MIXED_REVIEWS = [
    "Good concept, but the performance lags horribly on my device. Hoping for a patch soon.",
    "I like the core features, but the color scheme is jarring and makes long-term use difficult.",
    "Started great, but recent updates broke the sync feature. Fix the bugs, and I'll change my rating.",
    "It's decent for basic use, but the advanced functions are severely limited compared to competitors.",
    "I appreciate the effort, but the onboarding process was confusing, and I still don't know how to use half the tools."
]

def generate_mock_reviews(n=NUM_REVIEWS):
    """Generates a DataFrame of mock customer reviews with ratings."""
    data = []
    
    for i in range(n):
        app = random.choice(APP_NAMES)
        
        # Decide sentiment and rating
        sentiment = random.choices(['positive', 'negative', 'mixed'], weights=[0.45, 0.35, 0.20], k=1)[0]
        
        if sentiment == 'positive':
            review = random.choice(POSITIVE_REVIEWS)
            rating = random.randint(4, 5)
        elif sentiment == 'negative':
            review = random.choice(NEGATIVE_REVIEWS)
            rating = random.randint(1, 2)
        else: # mixed
            review = random.choice(MIXED_REVIEWS)
            rating = 3
            
        data.append({
            'app_name': app,
            'customer_review': review,
            'rating': rating,
            'review_id': i + 1
        })
        
    return pd.DataFrame(data)

def save_data(df):
    """Saves the generated DataFrame to a CSV file."""
    df.to_csv(OUTPUT_FILE, index=False)
    print(f"\n✅ Successfully generated {len(df)} mock reviews and saved to {OUTPUT_FILE}")

if __name__ == "__main__":
    df_reviews = generate_mock_reviews()
    save_data(df_reviews)
