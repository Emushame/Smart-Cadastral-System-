"""
==========================================================
Smart Cadastral System
Configuration File

Author : Édouard Mushame
==========================================================
"""

# =====================================================
# GENERAL SETTINGS
# =====================================================

RANDOM_SEED = 42

# Dataset size
NUMBER_OF_PARCELS = 100000
NUMBER_OF_OWNERS = 30000
NUMBER_OF_BUILDINGS = 80000
NUMBER_OF_TRANSACTIONS = 200000


# =====================================================
# LOCATION
# =====================================================

COUNTRY = "Democratic Republic of the Congo"
PROVINCE = "Lualaba"
CITY = "Kolwezi"

# Geographic center of Kolwezi
CITY_CENTER_LAT = -10.7148
CITY_CENTER_LON = 25.4724

# COMMUNES
COMMUNES = [
    "Dilala",
    "Manika"
]

# QUARTIERS
NEIGHBORHOODS = {
    "Dilala": [
        "Biashara",
        "Kasulo",
        "Joli Site",
        "Latin",
        "Mwangeji",
        "Golf"
    ],

    "Manika": [
        "Manika",
        "Kapata",
        "Musompo",
        "Kayeke",
        "Kasulo Extension",
        "Luilu"
    ]
}

#Types d'utilisation du terrain
LAND_USE = [
    "Residential",
    "Commercial",
    "Industrial",
    "Agricultural",
    "Mixed"
]

#Zonage
ZONING = [
    "Zone A",
    "Zone B",
    "Zone C",
    "Zone D"
]

# ROUTES
ROAD_TYPES = [
    "Asphalt",
    "Paved",
    "Earth"
]

#SOLS
SOIL_TYPES = [
    "Lateritic",
    "Clay",
    "Rocky",
    "Sandy"
]

#Qualité des constructions
CONSTRUCTION_QUALITY = [
    "Low",
    "Medium",
    "Good",
    "Excellent"
]

#Niveau de sécurité
SECURITY_LEVEL = [
    "Low",
    "Medium",
    "High"
]

#Densité
POPULATION_DENSITY = [
    "Low",
    "Medium",
    "High"
]

#Prix du m² par quartier
PRICE_PER_M2 = {

    "Golf": 420000,

    "Joli Site": 390000,

    "Biashara": 350000,

    "Kasulo": 300000,

    "Latin": 320000,

    "Mwangeji": 280000,

    "Kapata": 260000,

    "Musompo": 240000,

    "Kayeke": 220000,

    "Luilu": 180000,

    "Kasulo Extension": 200000,

    "Manika": 270000
}

#Coefficients
ZONE_COEFFICIENT = {

    "Zone A":1.40,

    "Zone B":1.20,

    "Zone C":1.00,

    "Zone D":0.80
}

ROAD_COEFFICIENT = {

    "Asphalt":1.20,

    "Paved":1.10,

    "Earth":0.90
}

LAND_USE_COEFFICIENT = {

    "Commercial":1.35,

    "Industrial":1.25,

    "Residential":1.10,

    "Mixed":1.15,

    "Agricultural":0.75
}

#Années de transaction
START_YEAR = 2010
END_YEAR = 2026

#Bruit aléatoire
NOISE_MIN = 0.95
NOISE_MAX = 1.05

if __name__ == "__main__":

    print("Configuration loaded successfully.")

    print(f"Number of parcels : {NUMBER_OF_PARCELS:,}")

    print(f"Number of owners : {NUMBER_OF_OWNERS:,}")