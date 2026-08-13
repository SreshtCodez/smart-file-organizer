import os
import shutil


# ==========================================
# SMART FILE ORGANIZER
# ==========================================

SOURCE_FOLDER = "test_files"


# File extension categories

FILE_CATEGORIES = {

    "Images": [
        ".jpg",
        ".jpeg",
        ".png",
        ".gif",
        ".webp"
    ],

    "Videos": [
        ".mp4",
        ".mkv",
        ".avi",
        ".mov",
        ".webm"
    ],

    "Music": [
        ".mp3",
        ".wav",
        ".flac",
        ".aac"
    ],

    "Documents": [
        ".pdf",
        ".doc",
        ".docx",
        ".txt",
        ".rtf"
    ],

    "Presentations": [
        ".ppt",
        ".pptx"
    ],

    "Spreadsheets": [
        ".xls",
        ".xlsx",
        ".csv"
    ],

    "Archives": [
        ".zip",
        ".rar",
        ".7z",
        ".tar",
        ".gz"
    ],

    "Code": [
        ".py",
        ".js",
        ".html",
        ".css",
        ".java",
        ".cpp",
        ".c"
    ]

}


def find_category(file_extension):
    """
    Find the correct category for a file extension.
    """

    for category, extensions in FILE_CATEGORIES.items():

        if file_extension in extensions:
            return category

    return "Others"


def organize_files():

    # Check whether the source folder exists

    if not os.path.exists(SOURCE_FOLDER):

        print("Error: test_files folder does not exist.")

        return


    # Get everything inside the folder

    files = os.listdir(SOURCE_FOLDER)


    # Process each item

    for file_name in files:

        file_path = os.path.join(
            SOURCE_FOLDER,
            file_name
        )


        # Ignore folders

        if os.path.isdir(file_path):

            continue


        # Get file extension

        file_extension = os.path.splitext(
            file_name
        )[1].lower()


        # Find category

        category = find_category(
            file_extension
        )


        # Create category folder

        category_folder = os.path.join(
            SOURCE_FOLDER,
            category
        )


        os.makedirs(
            category_folder,
            exist_ok=True
        )


        # Create destination path

        destination = os.path.join(
            category_folder,
            file_name
        )


        # Move the file

        shutil.move(
            file_path,
            destination
        )


        print(
            f"Moved: {file_name} → {category}/"
        )


    print()
    print("File organization completed successfully!")


# Start the program

if __name__ == "__main__":

    organize_files()