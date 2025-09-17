\# FC\_Assistant 🎤🤖



A personal voice assistant built with Python, featuring wake-word detection, voice commands, weather updates, and a custom web interface.



---



\## ✨ Features



\-   \*\*Wake-Word Detection\*\*: Powered by `pvporcupine` for efficient, low-latency hotword detection.

\-   \*\*Voice Command Recognition\*\*: Utilizes the `SpeechRecognition` library to understand and process commands.

\-   \*\*Audio I/O\*\*: Manages audio input and output using `pyaudio` and `sounddevice`.

\-   \*\*Live Weather Updates\*\*: Fetches and delivers real-time weather information for any location.

\-   \*\*Custom Web Interface\*\*: Provides a simple and clean UI built with HTML, CSS, and JavaScript for visual feedback.



---



\## 🚀 Getting Started



Follow these instructions to get a copy of the project up and running on your local machine.



\### Prerequisites



Make sure you have the following installed:

\-   Python 3.7+

\-   pip (Python package installer)

\-   Git



\### Installation



1\.  \*\*Clone the repository\*\* to your local machine:

&nbsp;   ```bash

&nbsp;   git clone \[https://github.com/ashique21/FC\_Assistant.git](https://github.com/ashique21/FC\_Assistant.git)

&nbsp;   ```



2\.  \*\*Navigate into the project directory\*\*:

&nbsp;   ```bash

&nbsp;   cd FC\_Assistant

&nbsp;   ```



3\.  \*\*Install the required dependencies\*\* using `requirements.txt`:

&nbsp;   ```bash

&nbsp;   pip install -r requirements.txt

&nbsp;   ```



---



\## ▶️ Usage



To run the assistant, execute the main Python script from the project's root directory:



```bash

python fc\_main.py



📂 Project Structure



FC\_Assistant/

├── fc\_main.py          # Main entry point for the application

├── fc\_ui.py            # Manages the graphical user interface

├── weather.py          # Handles weather API integration

├── web/                # Contains HTML, CSS, \& JS for the web UI

├── \*.ppn               # Wake-word models for Porcupine

└── requirements.txt    # List of project dependencies



✍️ Author

Muhammed Ashique K



