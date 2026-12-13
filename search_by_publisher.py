import sqlite3


def search_by_publisher(publisher):


    with sqlite3.connect('db/TopGamesDB.db') as connection:
        cursor = connection.cursor()

        cursor.execute('''

            SELECT Game.name, Publisher.name
            FROM Game
            JOIN GamePublisher ON Game.id = GamePublisher.gameId
            JOIN Publisher ON Publisher.id = GamePublisher.publisherId
            WHERE LOWER(Publisher.name) = LOWER(?)
            ORDER BY Game.name;

        ''', (publisher,) )

    return cursor.fetchall()

games = search_by_publisher('Rockstar Games')

for game in games:
    print(f'{game[0]}, {game[1]}')