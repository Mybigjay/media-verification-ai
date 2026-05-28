import exifread


def extract_metadata(uploaded_file):
    uploaded_file.seek(0)
    tags = exifread.process_file(uploaded_file)

    data = {}
    for tag, value in tags.items():
        if tag not in ("JPEGThumbnail", "TIFFThumbnail", "Filename", "EXIF MakerNote"):
            data[tag] = str(value)

    return data