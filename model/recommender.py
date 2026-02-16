import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from geopy.distance import geodesic

# Load sample job dataset
df = pd.read_csv('c:/JobRec/static/jobs.csv')


# Clean lat/lon
df = df[pd.to_numeric(df['lat'], errors='coerce').notnull()]
df = df[pd.to_numeric(df['lon'], errors='coerce').notnull()]
df['lat'] = df['lat'].astype(float)
df['lon'] = df['lon'].astype(float)

def get_recommendations(user_skills, user_location, use_current_location=False):
    user_location = user_location.replace('\t', ',').strip()
    user_latlon = tuple(map(float, user_location.split(',')))

    # Fixed range of 120 km for all cases
    max_distance = 120

    # Filter by proximity
    df['distance_km'] = df.apply(lambda row: geodesic(user_latlon, (row['lat'], row['lon'])).km, axis=1)
    nearby_jobs = df[df['distance_km'] <= max_distance]

    if nearby_jobs.empty:
        return []

    # Skill similarity
    tfidf = TfidfVectorizer()
    skill_matrix = tfidf.fit_transform(nearby_jobs['skills'])
    user_vector = tfidf.transform([user_skills])

    scores = cosine_similarity(user_vector, skill_matrix).flatten()
    nearby_jobs['score'] = scores

    top_jobs = nearby_jobs.sort_values(by='score', ascending=False).head(5)
    return top_jobs[['title', 'location', 'salary', 'experience', 'distance_km']].round(2).to_dict('records')