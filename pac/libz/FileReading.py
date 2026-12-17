import sqlite3 as sq

class FileInterpetter:
    """Read/Write to file types such as Json ~~or even to sql DBs (if added)~~  
    (NOTE: sql is added somewhere else)."""
    def LoadJsonFile(self, path:str):
        import json
        with open(path, "r") as file:
            data = json.load(file)

        return data

    def WriteJsonFile(self, path:str, data:object):
        import json
        with open(path, "w") as file:
            json.dump(data, file)

class sql:
    """SQL db reader and writer"""
    def OpenDB(path:str):
        """Creates the connection and cursor for the db, if no db is found, it auto makes the db if not found.  
        This is more intended as a way to learn sql.

        Important:
            The return values are required to be saved and used in all of the sql class.
            Otherwise it won't know what db you mean.
        
        :param path: The path to the db file, this assumes location of storage and paths from there.
        :type path: ``str``

        :return: A tuple containing connector and cursor
        :rtype: ``tuple[object|Connection, object|Cursor]``
        """
        con = sq.connect(f"../storage/{path}")
        cur = sq.Cursor(con)

        return con, cur

    def CreateTable(SQLhook:tuple[sq.Connection, sq.Cursor], name:str, columns:str):
        """Creates a table in a sql db, but first checks if this table already exists
        
        :param SQLhook: A tuple containing the connector and cursor of a db, this also is the return value of OpenDB()
        :type SQLhook:
        
        :return: ``None``"""
        con, cur = SQLhook
        cur.execute(f"""
CREATE TABLE IF NOT EXISTS {name}
{columns};
""")
        return

    def InsertData(SQLhook:tuple[sq.Connection, sq.Cursor], table:str, data:tuple):
        """Inserts data"""
        con, cur = SQLhook
        cur.execute(f"""
INSERT INTO {table}
VALUES {data}
""")
        con.commit()

    def AllSelect(SQLhook:tuple[sq.Connection, sq.Cursor], table:str):
        """Selects and sends ALL data from a table"""
        con, cur = SQLhook
        cur.execute(f"SELECT * FROM {table}")
        return cur.fetchall()