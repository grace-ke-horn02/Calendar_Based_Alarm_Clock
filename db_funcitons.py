import sqlite3
from datetime import date, time




def create_table():
    conn = sqlite3.connect('alarms.db')  # Creates a new database file if it doesn’t exist
    cursorObj = conn.cursor()
    creation_query_dates = """
        CREATE TABLE IF NOT EXISTS ALARMS_BY_DATE_BY_DATE (
            Dates DATE NOT NULL,
            Times TEXT NOT NULL,
            Name TEXT,
            Type TEXT
        );
    """
    creation_query_reoccuring= """
        CREATE TABLE IF NOT EXISTS ALARMS_REOCCURING (
            Times TEXT NOT NULL,
            Name TEXT,
            Type TEXT,
            Days_of_Week TEXT,
            Frequency TEXT, 
            Start DATE,
            End DATE
        );
    """

    #This table is listed by date, name, type 
    cursorObj.execute(creation_query_dates)
    cursorObj.execute(creation_query_reoccuring)
    conn.close()

def get_alams_on_date(d):
    conn = sqlite3.connect('alarms.db')  # Creates a new database file if it doesn’t exist
    cursorObj = conn.cursor()

    selectQuery = """
        SELECT * FROM ALARMS_BY_DATE WHERE Dates=?
    """

    cursorObj.execute(selectQuery,(d,))
    for row in cursorObj.fetchall():
        print(d, row)
    conn.close()

def add_alarms(dayx, timex, name="Alarm"):
    conn = sqlite3.connect('alarms.db')  # Creates a new database file if it doesn’t exist
    cursorObj = conn.cursor()

    time_string = timex.isoformat()

    addQuery = """
        INSERT INTO ALARMS_BY_DATE (Dates,Times,Name) VALUES (?, ?, ?)
    """
    cursorObj.execute(addQuery,(dayx,time_string,name))
    conn.commit()
    conn.close()

def clear_copies():
    conn = sqlite3.connect('alarms.db')  # Creates a new database file if it doesn’t exist
    cursorObj = conn.cursor()

    del_query = """
    DELETE FROM ALARMS_BY_DATE
    WHERE ROWID NOT IN (
        SELECT MIN(ROWID)
        FROM ALARMS_BY_DATE
        GROUP BY Dates, Times
    );
    """

    cursorObj.execute(del_query)
    conn.commit()
    conn.close()

create_table()
# clear_copies()
# d = [date(year=2025,month=10, day=15), date(year=2025,month=10,day=18),date(year=2025,month=11, day=15), date(year=2025,month=10, day=15)]
# Times = [time(hour=9,minute=0), time(hour=10,minute=20), time(hour=18,minute=23), time(hour=14,minute=23)]

# add_alarms(d[0], Times[0])
# add_alarms(d[1], Times[1], "Wake")
# add_alarms(d[2], Times[2], "Leave")
# add_alarms(d[3], Times[3], "Same Date")
# clear_copies()
# get_alams_on_date(d[1])
# get_alams_on_date(d[2])
# get_alams_on_date(d[0])