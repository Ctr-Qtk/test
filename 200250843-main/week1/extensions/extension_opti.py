# Define file in a dictionary for quick lookup
MIME_TYPES = {
    "jpg": "image/jpeg",
    "jpeg": "image/jpeg",
    "png": "image/png",
    "gif": "image/gif",
    "pdf": "application/pdf",
    "zip": "application/zip",
    "txt": "text/plain",
}

filename = input("What's the name of the file? ").strip().lower()

# Extract file extension
file_extension = filename.rsplit(".", 1)[-1] if "." in filename else "" # ,1 means we cut at most once and then consider only the last, rsplit better here than split

# Get MIME type or default to "application/octet-stream"
mime_type = MIME_TYPES.get(file_extension, "application/octet-stream")
print(mime_type)
