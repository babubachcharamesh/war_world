import pandas as pd
import random

def get_conflict_data():
    """
    Returns a comprehensive dataset of major historical and modern conflicts.
    Data is curated for visualization purposes.
    """
    conflicts = [
        {
            "name": "World War II",
            "period": "1939-1945",
            "type": "Global",
            "participants": ["Allies (USA, UK, USSR, etc.)", "Axis (Germany, Japan, Italy)"],
            "casualties": 75000000,
            "economic_cost_usd": 4000000000000,
            "region": "Global",
            "lat": 51.1657, "lon": 10.4515, # Focus on Europe
            "description": "The deadliest conflict in human history, involving the vast majority of the world's countries."
        },
        {
            "name": "World War I",
            "period": "1914-1918",
            "type": "Global",
            "participants": ["Entente (France, UK, Russia, USA)", "Central Powers (Germany, Austro-Hungary)"],
            "casualties": 20000000,
            "economic_cost_usd": 208000000000,
            "region": "Europe",
            "lat": 48.8566, "lon": 2.3522,
            "description": "The 'Great War' that reshaped the map of the world and ended several empires."
        },
        {
            "name": "Vietnam War",
            "period": "1955-1975",
            "type": "Cold War Proxy",
            "participants": ["North Vietnam", "South Vietnam (supported by USA)"],
            "casualties": 3500000,
            "economic_cost_usd": 168000000000,
            "region": "Southeast Asia",
            "lat": 14.0583, "lon": 108.2772,
            "description": "A major conflict of the Cold War era occurring in Vietnam, Laos, and Cambodia."
        },
        {
            "name": "Korean War",
            "period": "1950-1953",
            "type": "Cold War Proxy",
            "participants": ["North Korea (supported by China, USSR)", "South Korea (supported by UN, USA)"],
            "casualties": 3000000,
            "economic_cost_usd": 30000000000,
            "region": "East Asia",
            "lat": 38.3166, "lon": 127.2389,
            "description": "Began when North Korea invaded South Korea following a series of clashes along the border."
        },
        {
            "name": "Gulf War",
            "period": "1990-1991",
            "type": "Regional",
            "participants": ["Coalition (USA, UK, Saudi Arabia, etc.)", "Iraq"],
            "casualties": 50000,
            "economic_cost_usd": 102000000000,
            "region": "Middle East",
            "lat": 33.3152, "lon": 44.3661,
            "description": "Triggered by Iraq's invasion and annexation of Kuwait."
        },
        {
            "name": "Napoleonic Wars",
            "period": "1803-1815",
            "type": "Continental",
            "participants": ["French Empire", "Coalitions (UK, Russia, Prussia, Austria)"],
            "casualties": 5000000,
            "economic_cost_usd": 2000000000, # Adjusted for era roughly
            "region": "Europe",
            "lat": 48.2082, "lon": 16.3738,
            "description": "A series of major conflicts pitting the French Empire and its allies against a fluctuating array of European powers."
        },
        {
            "name": "Thirty Years' War",
            "period": "1618-1648",
            "type": "Religious/Political",
            "participants": ["Protestant States", "Catholic States (Holy Roman Empire)"],
            "casualties": 8000000,
            "economic_cost_usd": 500000000, # Estimated era value
            "region": "Europe",
            "lat": 50.0755, "lon": 14.4378,
            "description": "One of the longest and most destructive conflicts in European history."
        },
        {
            "name": "American Civil War",
            "period": "1861-1865",
            "type": "Civil War",
            "participants": ["Union", "Confederacy"],
            "casualties": 620000,
            "economic_cost_usd": 6700000000,
            "region": "North America",
            "lat": 38.8951, "lon": -77.0364,
            "description": "Fought in the United States primarily over the issues of slavery and states' rights."
        },
         {
            "name": "Modern Conflicts (Ongoing)",
            "period": "2022-Present",
            "type": "Interstate",
            "participants": ["Russia", "Ukraine (supported by NATO/EU)"],
            "casualties": 500000, # Rough Estimate
            "economic_cost_usd": 400000000000,
            "region": "Eastern Europe",
            "lat": 48.3794, "lon": 31.1656,
            "description": "A major ongoing conflict with significant global economic and geopolitical repercussions."
        }
    ]
    return pd.DataFrame(conflicts)

def get_country_war_stats():
    """Returns basic stats for country-wise comparisons"""
    data = {
        "Country": ["USA", "Russia", "Germany", "France", "UK", "China", "Japan", "Vietnam", "Iraq", "Ukraine"],
        "Total Wars": [12, 15, 10, 20, 18, 14, 8, 5, 6, 3],
        "Military Strength Index": [98.5, 92.0, 85.0, 88.0, 89.5, 95.0, 80.0, 45.0, 35.0, 65.0],
        "Nuclear Warheads": [5550, 6257, 0, 290, 225, 350, 0, 0, 0, 0],
        "Defense Budget (Billion USD)": [800, 70, 55, 50, 65, 250, 50, 10, 5, 40]
    }
    return pd.DataFrame(data)
