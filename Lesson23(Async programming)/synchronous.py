import time

def download_file():
    print("Downloading file...")
    time.sleep(2)
    print("File downloaded!")

def send_email():
    print("Sending file...")
    time.sleep(2)
    print("Email sent!")

download_file()
send_email()

print("All tasks completed!")