import os
import shutil
import csv

# 1. WRITE DATA INTO A TEXT FILE
try:
    # Open file in write mode
    file = open("sample.txt", "w")

    # Write data into file
    file.write("Hello Student!\n")
    file.write("This is Python File Handling.\n")

    # Close the file
    file.close()

    print("Text file created successfully.")

except Exception as e:
    print("Error while writing text file:", e)

# 2. READ DATA FROM A TEXT FILE
try:
    # Open file in read mode
    file = open("sample.txt", "r")

    # Read complete content
    content = file.read()

    # Display content
    print("\nReading Text File:")
    print(content)

    # Close file
    file.close()

except FileNotFoundError:
    print("File does not exist.")

except Exception as e:
    print("Error while reading file:", e)

# 3. WRITE DATA INTO CSV FILE
try:
    # Open CSV file in write mode
    with open("students.csv", "w", newline='') as csvfile:

        # Create CSV writer object
        writer = csv.writer(csvfile)

        # Write header
        writer.writerow(["ID", "Name", "Marks"])

        # Write student records
        writer.writerow([1, "Rahul", 85])
        writer.writerow([2, "Priya", 90])
        writer.writerow([3, "Aman", 78])

    print("CSV file created successfully.")

except Exception as e:
    print("Error while creating CSV file:", e)

# 4. READ DATA FROM CSV FILE
try:
    with open("students.csv", "r") as csvfile:

        # Read CSV content
        reader = csv.reader(csvfile)

        print("\nReading CSV File:")

        # Print each row
        for row in reader:
            print(row)

except FileNotFoundError:
    print("CSV file not found.")

except Exception as e:
    print("Error while reading CSV:", e)

# 5. RENAME A FILE
try:
    # Rename sample.txt to new_sample.txt
    os.rename("sample.txt", "new_sample.txt")

    print("\nFile renamed successfully.")

except FileNotFoundError:
    print("File not found for renaming.")

except Exception as e:
    print("Rename error:", e)

# 6. MOVE FILE TO ANOTHER FOLDER
try:
    # Create folder if it does not exist
    if not os.path.exists("backup"):
        os.mkdir("backup")

    # Move file into backup folder
    shutil.move("new_sample.txt", "backup/new_sample.txt")

    print("File moved successfully.")

except Exception as e:
    print("Move error:", e)

# 7. DELETE A FILE
try:
    # Delete CSV file
    os.remove("students.csv")

    print("CSV file deleted successfully.")

except FileNotFoundError:
    print("File already deleted.")

except Exception as e:
    print("Delete error:", e)

print("\nProgram executed successfully.")