import sqlite3
import numpy as np
import consants as constants
import pandas as pd
import garbage_handler as garbage
import datetime
from pandas_profiling import ProfileReport

db: sqlite3.Cursor = None
conn: sqlite3.Connection = None


def init():
    global db, conn

    conn = sqlite3.connect('data1.db', check_same_thread=False)
    db = conn.cursor()

    # create a table
    db.execute("""
    CREATE TABLE IF NOT EXISTS transfer_table (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        partner_person TEXT,
        target TEXT NOT NULL,
        value REAL NOT NULL,
        date DATE NOT NULL
    )
    """)
    conn.commit()

    # debug
    # for i in range(10):
    #     add_entry(
    #         np.random.choice(constants.ADMINS_IDs),
    #         np.random.choice(['Ahmed', 'ali', 'noah', None]),
    #         np.random.choice(['vacation', 'cleaning', 'docs', 'office']),
    #         np.random.uniform(-100, +100)
    #     )

    # conn.close()


def add_entry(user_id, partner_person, target, value):
    global db, conn
    if partner_person is None:
        partner_person = ''

    db.execute(f"""
    INSERT INTO transfer_table (user_id, partner_person, target, value, date) 
    VALUES ({user_id}, '{partner_person}', '{target}', {value}, '{_get_today()}')
    """)

    conn.commit()


def read_data(user_id):
    global db, conn
    return_list = []

    data = db.execute("SELECT * FROM transfer_table WHERE user_id=?", (user_id,)).fetchall()

    for (_, __, partner_person, target, value, date) in data:
        return_list.append(f'Date: {date}\nPartner: {partner_person}\nTarget: {target}\n Money: {value}')

    if len(return_list) == 0:
        return_msg = 'No data found'
    else:
        return_msg = f"You got {len(return_list)} entries"

    return return_msg, return_list


def export_data(user_id):
    data = db.execute("SELECT * FROM transfer_table WHERE user_id=?", (user_id,)).fetchall()

    if len(data) == 0:
        return_path = None
        return_msg = 'No data found, Cant generate a csv'
    else:
        return_path = garbage.allocate_path('csv')
        return_msg = f"You got {len(data)} entries, just wait the CSV file"

        partner_person_li = [x[2] for x in data]
        target_li = [x[3] for x in data]
        value_li = [x[4] for x in data]
        date_li = [x[5] for x in data]

        pd.DataFrame(
            {
                'Partner Person': partner_person_li,
                'Target': target_li,
                'Value': value_li,
                "Date": date_li,
            }
        ).to_csv(return_path, index=False)

    return return_msg, return_path


def export_html_report(user_id):
    data = db.execute("SELECT * FROM transfer_table WHERE user_id=?", (user_id,)).fetchall()
    if len(data) == 0:
        return_path = None
        return_msg = 'No data found, Cant generate a csv'
    else:
        return_msg = f"You got {len(data)} entries, just wait the CSV file"

        partner_person_li = [x[2] for x in data]
        target_li = [x[3] for x in data]
        value_li = [x[4] for x in data]
        date_li = [x[5] for x in data]

        df = pd.DataFrame(
            {
                'Partner Person': partner_person_li,
                'Target': target_li,
                'Value': value_li,
                "Date": [datetime.datetime.strptime(x, "%Y-%m-%d").date() for x in date_li],
            }
        )
        return_path = garbage.allocate_path('html')
        profile = ProfileReport(df, title="User Report", minimal=False, config_file='')  # minimal=True makes it lighter
        profile.to_file(return_path)
        return_msg = f"You got {len(df)} entries, just wait the HTML file"

    return return_msg, return_path


def _get_today():
    return datetime.date.today().isoformat()
