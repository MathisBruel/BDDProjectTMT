import sqlite3
import os

DB_NAME = "data.db"

class Database:
    def __init__(self):
        self.connection = None

    def get_connection(self):
        """Retourne une connexion active à la base de données (Singleton)"""
        if self.connection is None:
            self.connection = sqlite3.connect(DB_NAME)
            self.connection.execute("PRAGMA foreign_keys = ON")
            # Permet d'accéder aux colonnes par leur nom (ex: row['nom'])
            self.connection.row_factory = sqlite3.Row 
        return self.connection

    def close(self):
        """Ferme la connexion proprement"""
        if self.connection:
            self.connection.close()
            self.connection = None

    def setup(self):
        """Crée les tables à partir du fichier SQL"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Lecture du fichier SQL creation tables
        script_path = os.path.join("migration", "init_tables.sql")
        if os.path.exists(script_path):
            with open(script_path, "r", encoding="utf-8") as f:
                sql_script = f.read()
                try:
                    cursor.executescript(sql_script)
                    conn.commit()
                    print("Base de données initialisée.")
                except sqlite3.Error as e:
                    print(f"Erreur SQL lors du setup : {e}")
        else:
            print(f"Fichier SQL introuvable : {script_path}")
        
        # Vérification si les données existent déjà pour éviter les doublons
        cursor.execute("SELECT count(*) FROM espace")
        count_espace = cursor.fetchone()[0]
        
        if count_espace == 0:
            script_path_datas = os.path.join("migration", "init_datas.sql")
            if os.path.exists(script_path_datas):
                with open(script_path_datas, "r", encoding="utf-8") as f:
                    sql_script = f.read()
                    try:
                        cursor.executescript(sql_script)
                        conn.commit()
                        print("Données initialisées.")
                    except sqlite3.Error as e:
                        print(f"Erreur SQL lors du setup des données : {e}")
            else:
                print(f"Fichier SQL introuvable : {script_path_datas}")
        else:
            print(f"Données déjà présentes ({count_espace} espaces). Setup 'init_datas.sql' ignoré.")

        # Lecture du fichier SQL functions (Vues)
        script_path_functions = os.path.join("migration", "functions.sql")
        if os.path.exists(script_path_functions):
            with open(script_path_functions, "r", encoding="utf-8") as f:
                sql_script = f.read()
                try:
                    cursor.executescript(sql_script)
                    conn.commit()
                    print("Fonctions/Vues initialisées.")
                except sqlite3.Error as e:
                    print(f"Erreur SQL lors du setup des fonctions : {e}")
