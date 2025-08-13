# Voice Separation Tool

This project provides a Python tool to separate human voices from a mixed audio recording. It uses a pre-trained speech separation model from SpeechBrain to perform the separation.

## Features

- Separates voices from a `.wav` audio file.
- Uses a pre-trained Sepformer model from SpeechBrain.
- Provides a command-line interface for easy use.
- Can be used as a Python module in other projects.

## Installation

1.  **Clone the repository:**
    ```bash
    git clone <repository_url>
    cd <repository_name>
    ```

2.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

## Usage

### Command-Line Interface

You can use the `separate_voices.py` script to separate voices from an audio file.

```bash
python separate_voices.py --input <path_to_your_audio.wav> --output_dir <directory_to_save_results>
```

**Arguments:**

-   `--input`: (Required) The path to the input `.wav` file.
-   `--output_dir`: (Required) The directory where the separated `.wav` files will be saved.
-   `--model`: (Optional) The name or path to a SpeechBrain separation model. Defaults to `speechbrain/sepformer-wsj02mix`.

**Example:**

```bash
python separate_voices.py --input my_audio_mix.wav --output_dir ./separated_voices
```

This will create a `separated_voices` directory and save the separated audio tracks as `speaker1.wav`, `speaker2.wav`, etc., inside it.

### As a Python Module

You can also use the `VoiceSeparator` class in your own Python code.

```python
from audio_separator.separator import VoiceSeparator

# Initialize the separator
separator = VoiceSeparator()

# Separate the voices
input_file = "my_audio_mix.wav"
output_dir = "./separated_voices"
separator.separate_voices(input_file, output_dir)
```
