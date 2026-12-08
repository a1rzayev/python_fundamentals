import time
# ~9 seconds for all

def task1():
    print("Task1 started")
    time.sleep(3)
    print("Task1 finished")

def task2():
    print("Task2 started")
    time.sleep(3)
    print("Task2 finished")

def task3():
    print("Task3 started")
    time.sleep(3)
    print("Task3 finished")

start = time.time() # creating instance of start_time object to measure

task1()
task2()
task3()

end = time.time() # creating instance of end_time object to measure

print(f"Total time: {end - start:.2f} seconds")