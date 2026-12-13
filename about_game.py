import sqlite3

def get_all_games():

    with sqlite3.connect('db/TopGamesDB.db') as connection:
        cursor = connection.cursor()

        cursor.execute('''
            SELECT id, name, releaseYear
            FROM Game
            ORDER BY releaseYear; 
            ''')

        return cursor.fetchall()



def get_games_with_genres():

    with sqlite3.connect('db/TopGamesDB.db') as connection:
        cursor = connection.cursor()

        cursor.execute('''
            SELECT Game.name, Genre.name
            FROM Game
            JOIN GenreInGame ON Game.id = GenreInGame.gameId
            JOIN Genre ON Genre.id = GenreInGame.genreId
            ORDER BY Game.name, Genre.name; 
            ''')

        return cursor.fetchall()



def search_games(keyword):

    keyword_lower = keyword.lower()

    with sqlite3.connect('db/TopGamesDB.db') as connection:
        cursor = connection.cursor()

        cursor.execute('''

            SELECT id, name, releaseYear
            FROM Game
            WHERE LOWER(name) LIKE?
            ORDER BY name;

        ''', (f'%{keyword}%',))

    return cursor.fetchall()

games = search_games('zel')

for game in games:
    print(game)


















for game in games:
    print(f'Game: {game[0]}. Genre: {game[1]}.')



