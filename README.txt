GIF Creator with Python

Project Description

This project combines multiple images and converts them into a looping
GIF using Python and the Pillow library.

Requirements

-   Python 3.10 / 3.11 / 3.12 (Recommended)
-   Virtual Environment (recommended)
-   Pillow library

Installation

1.  Create and activate a virtual environment:

    python -m venv venv venv

2.  Install dependencies:

    pip install pillow

Project Structure

GIF creator/ │ ├── gif_creator.py ├── team-pic1.png ├── team-pic2.png
├── team.gif (generated) └── venv/

How to Run

Inside the activated virtual environment:

python gif_creator.py

If successful, you will see:

GIF created successfully!

Customization Ideas

-   Add more images to the filenames list
-   Change frame duration
-   Resize images before saving
-   Add text overlays
-   Convert videos to GIF

Author

Created as part of Python learning and image processing practice.
