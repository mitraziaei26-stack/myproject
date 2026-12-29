import sqlite3
from pathlib import Path
db_path = Path(__file__).resolve().parent.parent / "salon.db"
def connect_db():
    connection = sqlite3.connect(db_path)
    return connection

def create_tables():
    connection = connect_db()
    cursor = connection.cursor()
#جدول مشتریان
    cursor.execute("""
        create table if not exists customers (
            id integer primary key autoincrement,
            name text not null,
            price integer not null
            )
        """)
#جدول نوبت ها
    cursor.execute("""
        create table if not exists appointments(
            id integer primary key autoincrement,
            customer_id integer not null,
            service_id integer not null,
            appointment_date text not null,
            appointment_time text not null,
            status text default 'رزرو شده',
            foreign key (customer_id)references customers(id),
            foreign key (service_id)references services(id)
            )
        """)
#جدول پرداخت ها
    cursor.execute("""
        create table if not exists payments(
            id integer primary key autoincrement,
            appointment_id integer not null,
            amount_data text,
            foreign key (appointment_id)references appointments(id)
            )
        """)
    connection.commit()
    connection.close()
if __name__=="__main__":
    create_tables()
    print("دیتابیس با موفقیت ساخته شد!")