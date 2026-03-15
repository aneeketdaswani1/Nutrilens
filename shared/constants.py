"""
Shared types and constants
"""

# Food classes
FOOD_101_CLASSES = [
    'apple_pie', 'baby_back_ribs', 'baklava', 'beef_carpaccio', 'beef_tartare',
    'beet_salad', 'beignets', 'bibimbap', 'biscotti', 'black_bean_soup',
    'black_eyed_peas', 'blood_orange', 'blow_fish', 'blue_cheese', 'blue_crab',
    'blueberry_muffin', 'boiled_eggs', 'bolognese', 'bread', 'breakfast_burrito',
    'brick', 'brie_cheese', 'broccoli', 'broken_rice', 'brown_rice',
    'brownies', 'bruschetta', 'brussels_sprouts', 'bubble_tea', 'buckwheat_groats',
    'budino', 'buffalo_wings', 'bulalo', 'bundt_cake', 'bunny_chow',
    'burgers', 'burrata', 'burritos', 'butter_chicken', 'buttermilk_pancakes',
    'butternut_squash_soup', 'cacio_e_pepe', 'caesar_salad', 'cafe_au_lait', 'cake',
    'calf_liver', 'callaloo', 'calzone', 'cambodian_soup', 'camel',
    'camera', 'campfire', 'can', 'canadian_bacon', 'cannelloni',
    'cannoli', 'cant', 'cantaloupe', 'caper', 'caprese_salad',
    'caramel', 'caramels', 'carb', 'carbine', 'carbonara',
    'cardamom', 'cardoon', 'care', 'carefree', 'caregiver',
    'career', 'carefree', 'caregiver', 'careful', 'careless',
    'carer', 'caress', 'caretaker', 'careworn', 'carfare',
    'carful', 'cargo', 'cargoes', 'carhouses', 'carhop',
    'caries', 'carinata', 'caring', 'cariosities', 'cariosity',
    'caritas', 'carites', 'carking', 'carl', 'carle',
    'carless', 'carlett', 'carley', 'carlin', 'carling',
    'carload', 'carloads', 'carlock', 'carlos', 'carlot',
    'carlotta', 'carlyle', 'carman', 'carmark', 'carmine',
    'carmina', 'carminative', 'carmine', 'carnicer', 'carniceria',
    'carnicero', 'carnicom', 'carnie', 'carnies', 'carnival'
]

# Meal types
MEAL_TYPES = ['breakfast', 'lunch', 'dinner', 'snack']

# User plans
USER_PLANS = ['free', 'pro', 'enterprise']

# Free tier limits
FREE_TIER_SCANS_PER_MONTH = 50
PRO_TIER_SCANS_PER_MONTH = 500
ENTERPRISE_TIER_SCANS_PER_MONTH = float('inf')

# Model info
MODEL_VERSIONS = {
    'detector': 'yolov8m-v1',
    'classifier': 'efficientnet_b5-v1',
    'portion': 'efficientnet_b0-mse-v1',
    'nutrition': 'lookup_mlp_ensemble-v1'
}

# Performance targets
PERFORMANCE_TARGETS = {
    'detection_map50': 0.85,
    'classification_accuracy': 0.92,
    'portion_mae': 30,  # grams
    'portion_mape': 0.20,  # 20%
    'inference_latency_gpu': 500,  # ms
    'inference_latency_cpu': 2000,  # ms
}
