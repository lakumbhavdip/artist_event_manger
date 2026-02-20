import json
import random
from datetime import datetime, timedelta

def generate_data():
    artists_list = [
        "The Weeknd", "Taylor Swift", "Drake", "Beyonce", "Ed Sheeran", 
        "Justin Bieber", "Ariana Grande", "Bruno Mars", "Dua Lipa", "Post Malone", 
        "Coldplay", "Imagine Dragons", "Lady Gaga", "Shakira", "Eminem", 
        "Rihanna", "Adele", "Travis Scott", "Katy Perry", "Kendrick Lamar",
        "Billie Eilish", "Harry Styles", "Doja Cat", "Olivia Rodrigo", "Bad Bunny"
    ]
    
    event_names = [
        "Summer Music Festival", "World Tour 2026", "Live Concert", "Acoustic Night", 
        "Gala Performance", "Album Launch Party", "City Jazz Festival", "Rock Blast", 
        "Pop Up Show", "Charity Event", "Midnight Session", "Rooftop Gig", 
        "Electric Forest", "Sound Wave", "Neon Nights"
    ]

    fixture = []
    
    # 1. Generate 20 Artists
    for i, name in enumerate(artists_list, 1):
        fixture.append({
            "model": "management.artist",
            "pk": i,
            "fields": {
                "name": name,
                "created_at": datetime.now().isoformat()
            }
        })

    # 2. Generate 30 Events
    start_date = datetime(2026, 2, 20)
    end_date = datetime(2026, 3, 2)
    delta_days = (end_date - start_date).days
    
    used_combos = set()
    
    count = 0
    while count < 30:
        name_choice = random.choice(event_names)
        # Random date between start_date and end_date
        days_ahead = random.randint(0, delta_days)
        event_date = (start_date + timedelta(days=days_ahead)).date().isoformat()
        
        # Check for unique_together constraint (name, event_date)
        if (name_choice, event_date) in used_combos:
            # If we run out of unique combinations in a small window, we'll loop too much.
            # But 15 names * 11 days = 165 combos. 30 events is fine.
            continue
            
        used_combos.add((name_choice, event_date))
        
        # Randomly assign 1 to 3 artists
        num_artists = random.randint(1, 3)
        assigned_artists = random.sample(range(1, 21), num_artists)
        
        fixture.append({
            "model": "management.event",
            "pk": count + 1,
            "fields": {
                "name": name_choice,
                "event_date": event_date,
                "created_at": datetime.now().isoformat(),
                "artists": assigned_artists
            }
        })
        count += 1

    with open('dummy_data.json', 'w') as f:
        json.dump(fixture, f, indent=4)

    print("Successfully generated dummy_data.json with 50 records (20 artists, 30 events).")

if __name__ == "__main__":
    generate_data()
