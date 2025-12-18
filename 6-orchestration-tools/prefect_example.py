import requests
import sqlite3
from prefect import task, flow

@task(retries=3, retry_delay_seconds=5)
def extract_pokemon_data(pokemon_id: int):
    """Extract data for a single Pokemon from the PokeAPI."""
    url = f"https://pokeapi.co/api/v2/pokemon/{pokemon_id}"
    response = requests.get(url)
    response.raise_for_status()
    return response.json()

@task
def transform_pokemon_data(pokemon_data: dict):
    """Transform the raw Pokemon data into a simplified format."""
    return {
        "id": pokemon_data["id"],
        "name": pokemon_data["name"],
        "height": pokemon_data["height"],
        "weight": pokemon_data["weight"],
        "base_experience": pokemon_data["base_experience"],
    }

@task
def load_pokemon_data(pokemon_data: dict):
    """Load the transformed Pokemon data into a SQLite database."""
    conn = sqlite3.connect("pokemon.db")
    cursor = conn.cursor()
    
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS pokemon
    (id INTEGER PRIMARY KEY, name TEXT, height INTEGER, weight INTEGER, base_experience INTEGER)
    ''')
    
    cursor.execute('''
    INSERT OR REPLACE INTO pokemon (id, name, height, weight, base_experience)
    VALUES (:id, :name, :height, :weight, :base_experience)
    ''', pokemon_data)
    
    conn.commit()
    conn.close()

@flow
def pokemon_etl_flow(start_id: int = 1, end_id: int = 10):
    """Main ETL flow to process Pokemon data."""
    for pokemon_id in range(start_id, end_id + 1):
        raw_data = extract_pokemon_data(pokemon_id)
        transformed_data = transform_pokemon_data(raw_data)
        load_pokemon_data(transformed_data)

if __name__ == "__main__":
    pokemon_etl_flow()