import time
import datetime

FOCUS_TIME = 25 * 60
BREAK_TIME = 5 * 60
LONG_BREAK = 15 * 60

session_count = 0
total_study_time = 0


def countdown(seconds):
    while seconds:
        mins, secs = divmod(seconds, 60)
        timer = f"{mins:02d}:{secs:02d}"
        print("Time left:", timer, end="\r")
        time.sleep(1)
        seconds -= 1
    print()


def focus_session():
    global session_count
    global total_study_time

    print("\nFocus session started. Stay concentrated.")
    countdown(FOCUS_TIME)

    session_count += 1
    total_study_time += 25

    print("Session completed. Great work!")


def break_session():
    print("\nTake a short break.")
    countdown(BREAK_TIME)
    print("Break finished. Back to work.")


def long_break():
    print("\nTime for a long break.")
    countdown(LONG_BREAK)
    print("Long break finished.")


def save_log():
    today = datetime.date.today()

    with open("study_log.txt", "a") as file:
        file.write(f"{today} | Sessions: {session_count} | Study Time: {total_study_time} minutes\n")


def show_report():
    print("\nStudy Report")
    print("Sessions completed:", session_count)
    print("Total study time:", total_study_time, "minutes")


while True:

    print("\nSMART STUDY TIMER")
    print("1 Start Study Session")
    print("2 View Study Report")
    print("3 Exit")

    choice = input("Choose option: ")

    if choice == "1":

        focus_session()

        if session_count % 4 == 0:
            long_break()
        else:
            break_session()

    elif choice == "2":
        show_report()

    elif choice == "3":
        save_log()
        print("Study data saved. Goodbye.")
        break

    else:
        print("Invalid option.")
