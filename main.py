import sqlite3
import os

def create_database():
    if os.path.exists("students.db"):
        os.remove("students.db")

    sqlite3.connect()


def main():
    print("sql with python")


if __name__ == "__main__":
    main()