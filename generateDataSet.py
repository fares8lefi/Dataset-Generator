"""
=====================================================
        SKILLPATH - DATASET GENERATOR
=====================================================

Ce script génère des données synthétiques pour :
- Utilisateurs
- Cours
- Activités
- Recommandations

Objectif :
Créer un dataset réaliste pour entraîner un modèle
de recommandation en Machine Learning.

Pour exécuter :
    python generate_dataset.py
=====================================================
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
import os


# =====================================================
# CONFIGURATION GLOBALE
# =====================================================

class Config:
    """
    Tous les paramètres modifiables sont ici.
    Changez uniquement ces valeurs si vous
    voulez générer plus ou moins de données.
    """

    # Paramètres dataset
    NUM_USERS = 500
    NUM_COURSES = 120
    NUM_ACTIVITIES = 3000
    NUM_RECOMMENDATIONS = 2000

    # Données possibles
    DOMAINES = ['Informatique', 'Langues', 'Science', 'Business']
    STYLES = ['visuel', 'auditif', 'pratique', 'mixte']
    ACTIVITY_TYPES = ['vue', 'inscription', 'quiz', 'video', 'avis']
    METHODS = ['content_based', 'collaborative', 'hybrid']


# Fixer la seed pour avoir les mêmes résultats à chaque exécution
np.random.seed(42)
random.seed(42)


# =====================================================
# GÉNÉRATION DES UTILISATEURS
# =====================================================

class UserGenerator:

    @staticmethod
    def generate():
        """
        Génère une liste d'utilisateurs fictifs.
        Retourne un DataFrame pandas.
        """

        users = []

        for user_id in range(1, Config.NUM_USERS + 1):
            users.append({
                "user_id": user_id,
                "email": f"user{user_id}@skillpath.com",
                "domaine": random.choice(Config.DOMAINES),
                "style": random.choice(Config.STYLES),
                "created_at": datetime.now() - timedelta(days=random.randint(1, 365))
            })

        return pd.DataFrame(users)


# =====================================================
# GÉNÉRATION DES COURS
# =====================================================

class CourseGenerator:

    COURSE_LIST = [
        "Python", "JavaScript", "React",
        "Machine Learning", "SQL",
        "Marketing Digital", "UI/UX Design"
    ]

    @staticmethod
    def generate():
        """
        Génère des cours avec prix, note et popularité.
        """

        courses = []

        for course_id in range(1, Config.NUM_COURSES + 1):
            title = random.choice(CourseGenerator.COURSE_LIST)

            courses.append({
                "course_id": course_id,
                "title": f"{title} {course_id}",
                "price": random.randint(20, 200),
                "rating": round(random.uniform(3.0, 5.0), 2),
                "enrollments": random.randint(50, 5000)
            })

        return pd.DataFrame(courses)


# =====================================================
# GÉNÉRATION DES ACTIVITÉS
# =====================================================

class ActivityGenerator:

    @staticmethod
    def generate(users_df, courses_df):
        """
        Génère les interactions entre utilisateurs et cours.
        Exemple : vue, inscription, quiz...
        """

        activities = []

        for activity_id in range(1, Config.NUM_ACTIVITIES + 1):

            user = users_df.sample(1).iloc[0]
            course = courses_df.sample(1).iloc[0]

            activities.append({
                "activity_id": activity_id,
                "user_id": user["user_id"],
                "course_id": course["course_id"],
                "type": random.choice(Config.ACTIVITY_TYPES),
                "created_at": datetime.now() - timedelta(days=random.randint(1, 180))
            })

        return pd.DataFrame(activities)


# =====================================================
# GÉNÉRATION DES RECOMMANDATIONS
# =====================================================

class RecommendationGenerator:

    @staticmethod
    def generate(users_df, courses_df):
        """
        Génère des recommandations avec un score calculé.
        Le score est basé sur :
        - Popularité du cours
        - Note moyenne
        """

        recommendations = []

        for rec_id in range(1, Config.NUM_RECOMMENDATIONS + 1):

            user = users_df.sample(1).iloc[0]
            course = courses_df.sample(1).iloc[0]

            # Score simple basé sur rating + popularité
            score = (course["rating"] * 0.6 +
                     (course["enrollments"] / 5000) * 0.4) * 20

            recommendations.append({
                "recommendation_id": rec_id,
                "user_id": user["user_id"],
                "course_id": course["course_id"],
                "score": round(score, 2),
                "method": random.choice(Config.METHODS)
            })

        return pd.DataFrame(recommendations)


# =====================================================
# EXPORT DES DONNÉES
# =====================================================

def export_data(users, courses, activities, recommendations):
    """
    Exporte tous les fichiers en CSV.
    """

    folder = "skillpath_dataset"

    if not os.path.exists(folder):
        os.makedirs(folder)

    users.to_csv(f"{folder}/users.csv", index=False)
    courses.to_csv(f"{folder}/courses.csv", index=False)
    activities.to_csv(f"{folder}/activities.csv", index=False)
    recommendations.to_csv(f"{folder}/recommendations.csv", index=False)

    print(" Données exportées dans le dossier :", folder)


# =====================================================
# FONCTION PRINCIPALE
# =====================================================

def main():
    """
    Pipeline complet de génération.
    """

    print(" Génération du dataset...")

    users = UserGenerator.generate()
    courses = CourseGenerator.generate()
    activities = ActivityGenerator.generate(users, courses)
    recommendations = RecommendationGenerator.generate(users, courses)

    export_data(users, courses, activities, recommendations)

    print("Dataset prêt pour entraînement ML ")


# =====================================================
# EXÉCUTION
# =====================================================

if __name__ == "__main__":
    main()
