import argparse
import os
from audio_separator.separator import VoiceSeparator

def main():
    """
    Main function to run the voice separation from the command line.
    """
    parser = argparse.ArgumentParser(description="Separate voices from an audio file.")
    parser.add_argument("--input", required=True, help="Path to the input audio file.")
    parser.add_argument("--output_dir", required=True, help="Folder where separated files will be saved.")
    parser.add_argument("--model", default="speechbrain/sepformer-wsj02mix", help="Optional: model name or path.")

    args = parser.parse_args()

    # Create the voice separator
    separator = VoiceSeparator(model_id=args.model)

    # Separate the voices
    separator.separate_voices(args.input, args.output_dir)

if __name__ == "__main__":
    main()
