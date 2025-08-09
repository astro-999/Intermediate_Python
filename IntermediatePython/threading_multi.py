from concurrent.futures import ThreadPoolExecutor
from time import sleep


def database_connection(query):
    print(f"Querying the database: query: {query}")
    sleep(6)
    print(f"Database Result: -----")


with ThreadPoolExecutor(max_workers=3) as executor:
    thrd1 = executor.submit(database_connection, "Alice")
    thrd2 = executor.submit(database_connection, "Bob")
    thrd3 = executor.submit(database_connection, "Oggy")
    thrd4 = executor.submit(database_connection, "Jack")
    thrd1.result()
    thrd2.result()
    thrd3.result()
    thrd4.result()

print("ALl task completed ")
