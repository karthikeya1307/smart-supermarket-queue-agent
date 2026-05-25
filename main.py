import tkinter as tk
import matplotlib.pyplot as plt
import sqlite3


# DATABASE CONNECTION
conn = sqlite3.connect("supermarket.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS supermarket_data (
    counter1 INTEGER,
    counter2 INTEGER,
    counter3 INTEGER,
    speed1 INTEGER,
    speed2 INTEGER,
    speed3 INTEGER,
    best_counter TEXT,
    waiting_time INTEGER
)
""")

conn.commit()


# LOGIN FUNCTION
def login():

    username = username_entry.get()
    password = password_entry.get()

    if username == "admin" and password == "1234":

        login_result.config(
            text="Login Successful",
            fg="green"
        )

        login_window.destroy()

        open_main_window()

    else:

        login_result.config(
            text="Invalid Username or Password",
            fg="red"
        )


# HISTORY WINDOW
def show_history():

    history_window = tk.Toplevel()

    history_window.title("Queue History")
    history_window.geometry("700x400")

    text_box = tk.Text(history_window, font=("Arial", 11))

    text_box.pack(fill="both", expand=True)

    cursor.execute("SELECT * FROM supermarket_data")

    records = cursor.fetchall()

    text_box.insert(
        tk.END,
        "C1   C2   C3   S1   S2   S3   BEST COUNTER   WAIT\n\n"
    )

    for row in records:

        line = f"{row[0]}     {row[1]}     {row[2]}     "
        line += f"{row[3]}     {row[4]}     {row[5]}     "
        line += f"{row[6]}     {row[7]} mins\n"

        text_box.insert(tk.END, line)


# ANALYTICS DASHBOARD
def show_analytics():

    analytics_window = tk.Toplevel()

    analytics_window.title("Analytics Dashboard")
    analytics_window.geometry("500x400")

    text = tk.Text(
        analytics_window,
        font=("Arial", 12)
    )

    text.pack(fill="both", expand=True)

    # TOTAL RECORDS
    cursor.execute("SELECT COUNT(*) FROM supermarket_data")
    total_records = cursor.fetchone()[0]

    # AVERAGE WAIT TIME
    cursor.execute("SELECT AVG(waiting_time) FROM supermarket_data")
    avg_wait = cursor.fetchone()[0]

    # MOST COMMON BEST COUNTER
    cursor.execute("""
    SELECT best_counter, COUNT(best_counter)
    FROM supermarket_data
    GROUP BY best_counter
    ORDER BY COUNT(best_counter) DESC
    LIMIT 1
    """)

    best_counter_data = cursor.fetchone()

    text.insert(tk.END, "SMART SUPERMARKET ANALYTICS\n\n")

    text.insert(
        tk.END,
        f"Total Queue Records: {total_records}\n\n"
    )

    if avg_wait:

        text.insert(
            tk.END,
            f"Average Waiting Time: {round(avg_wait, 2)} minutes\n\n"
        )

    if best_counter_data:

        text.insert(
            tk.END,
            f"Most Recommended Counter: {best_counter_data[0]}\n\n"
        )

    text.insert(
        tk.END,
        "System Status: ACTIVE\n"
    )

    text.insert(
        tk.END,
        "AI Prediction Engine: RUNNING\n"
    )


# MAIN WINDOW
def open_main_window():

    def check_best_counter():

        try:

            # CUSTOMER INPUTS
            counter1 = int(entry1.get())
            counter2 = int(entry2.get())
            counter3 = int(entry3.get())

            # BILLING SPEED INPUTS
            speed1 = int(speed_entry1.get())
            speed2 = int(speed_entry2.get())
            speed3 = int(speed_entry3.get())

            # QUEUE DATA
            queues = {
                "Counter 1": counter1,
                "Counter 2": counter2,
                "Counter 3": counter3
            }

            # SPEED DATA
            speeds = {
                "Counter 1": speed1,
                "Counter 2": speed2,
                "Counter 3": speed3
            }

            # WAITING TIME CALCULATION
            waiting_times = {}

            for counter in queues:
                waiting_times[counter] = queues[counter] * speeds[counter]

            # BEST COUNTER
            best_counter = min(waiting_times, key=waiting_times.get)

            # RESULT
            result = f"Best Counter: {best_counter}\n"
            result += f"Estimated Wait Time: {waiting_times[best_counter]} minutes\n\n"

            overload = False

            # ALERTS + PREDICTIONS
            for counter in queues:

                if queues[counter] >= 7:
                    overload = True
                    result += f"ALERT: {counter} is overloaded\n"

                elif queues[counter] >= 5:
                    result += f"PREDICTION: {counter} may become crowded soon\n"

            # SHOW RESULT
            result_label.config(text=result)

            # RESULT COLOR
            if overload:
                result_label.config(fg="red")
            else:
                result_label.config(fg="green")

            # SAVE DATA TO DATABASE
            cursor.execute("""
            INSERT INTO supermarket_data VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                counter1,
                counter2,
                counter3,
                speed1,
                speed2,
                speed3,
                best_counter,
                waiting_times[best_counter]
            ))

            conn.commit()

            # GRAPH
            counters = list(queues.keys())
            customers = list(queues.values())

            plt.bar(counters, customers)

            plt.title("Smart Supermarket Queue Analysis")
            plt.xlabel("Counters")
            plt.ylabel("Number of Customers")

            plt.show()

        except:

            result_label.config(
                text="Please enter valid numbers only!",
                fg="red"
            )

    # MAIN APPLICATION WINDOW
    window = tk.Tk()

    window.title("Smart Supermarket Queue Agent")
    window.geometry("550x800")
    window.configure(bg="lightblue")

    # TITLE
    title = tk.Label(
        window,
        text="Smart Supermarket Queue Agent",
        font=("Arial", 20, "bold"),
        bg="lightblue",
        fg="darkblue"
    )

    title.pack(pady=20)

    # CUSTOMER INPUTS

    tk.Label(
        window,
        text="Customers in Counter 1",
        font=("Arial", 12),
        bg="lightblue"
    ).pack()

    entry1 = tk.Entry(window, font=("Arial", 12))
    entry1.pack(pady=5)

    tk.Label(
        window,
        text="Customers in Counter 2",
        font=("Arial", 12),
        bg="lightblue"
    ).pack()

    entry2 = tk.Entry(window, font=("Arial", 12))
    entry2.pack(pady=5)

    tk.Label(
        window,
        text="Customers in Counter 3",
        font=("Arial", 12),
        bg="lightblue"
    ).pack()

    entry3 = tk.Entry(window, font=("Arial", 12))
    entry3.pack(pady=5)

    # BILLING SPEED INPUTS

    tk.Label(
        window,
        text="Billing Speed Counter 1",
        font=("Arial", 12),
        bg="lightblue"
    ).pack()

    speed_entry1 = tk.Entry(window, font=("Arial", 12))
    speed_entry1.pack(pady=5)

    tk.Label(
        window,
        text="Billing Speed Counter 2",
        font=("Arial", 12),
        bg="lightblue"
    ).pack()

    speed_entry2 = tk.Entry(window, font=("Arial", 12))
    speed_entry2.pack(pady=5)

    tk.Label(
        window,
        text="Billing Speed Counter 3",
        font=("Arial", 12),
        bg="lightblue"
    ).pack()

    speed_entry3 = tk.Entry(window, font=("Arial", 12))
    speed_entry3.pack(pady=5)

    # CHECK BUTTON
    check_button = tk.Button(
        window,
        text="Check Best Counter",
        font=("Arial", 13, "bold"),
        bg="green",
        fg="white",
        padx=10,
        pady=5,
        command=check_best_counter
    )

    check_button.pack(pady=20)

    # HISTORY BUTTON
    history_button = tk.Button(
        window,
        text="View History",
        font=("Arial", 12, "bold"),
        bg="blue",
        fg="white",
        command=show_history
    )

    history_button.pack(pady=10)

    # ANALYTICS BUTTON
    analytics_button = tk.Button(
        window,
        text="Analytics Dashboard",
        font=("Arial", 12, "bold"),
        bg="purple",
        fg="white",
        command=show_analytics
    )

    analytics_button.pack(pady=10)

    # RESULT LABEL
    result_label = tk.Label(
        window,
        text="",
        font=("Arial", 13, "bold"),
        bg="lightblue",
        justify="left"
    )

    result_label.pack(pady=20)

    window.mainloop()


# LOGIN WINDOW
login_window = tk.Tk()

login_window.title("Login")
login_window.geometry("350x300")
login_window.configure(bg="lightyellow")

# LOGIN TITLE
tk.Label(
    login_window,
    text="Smart Supermarket Login",
    font=("Arial", 16, "bold"),
    bg="lightyellow"
).pack(pady=20)

# USERNAME
tk.Label(
    login_window,
    text="Username",
    bg="lightyellow"
).pack()

username_entry = tk.Entry(login_window)
username_entry.pack(pady=5)

# PASSWORD
tk.Label(
    login_window,
    text="Password",
    bg="lightyellow"
).pack()

password_entry = tk.Entry(login_window, show="*")
password_entry.pack(pady=5)

# LOGIN BUTTON
login_button = tk.Button(
    login_window,
    text="Login",
    bg="green",
    fg="white",
    command=login
)

login_button.pack(pady=20)

# LOGIN RESULT
login_result = tk.Label(
    login_window,
    text="",
    bg="lightyellow",
    font=("Arial", 11, "bold")
)

login_result.pack()

# RUN LOGIN WINDOW
login_window.mainloop()