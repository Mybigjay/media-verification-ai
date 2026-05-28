import exifread

def extract_metadata(uploaded_file):
    """
    Extract EXIF metadata from uploaded image file stream.
    """
    uploaded_file.seek(0)
    tags = exifread.process_file(uploaded_file)
    metadata = {}

    for tag, value in tags.items():
        if tag not in ("JPEGThumbnail", "TIFFThumbnail", "Filename", "EXIF MakerNote"):
            metadata[tag] = str(value)

    return metadata