import os
import torch
import torchaudio
from speechbrain.pretrained import SepformerSeparation as separator
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class VoiceSeparator:
    """
    A class to separate voices from an audio file using a pre-trained SpeechBrain model.
    """
    def __init__(self, model_id="speechbrain/sepformer-wsj02mix", savedir="pretrained_models"):
        """
        Initializes the VoiceSeparator with a specified model.
        Args:
            model_id (str): The ID of the pre-trained model to use.
            savedir (str): The directory where the pretrained models will be saved.
        """
        self.model_id = model_id
        self.savedir = savedir
        self.model = None

    def load_model(self):
        """
        Loads the pre-trained model.
        """
        logging.info(f"Loading model: {self.model_id}")
        try:
            self.model = separator.from_hparams(source=self.model_id, savedir=self.savedir)
            logging.info("Model loaded successfully.")
        except Exception as e:
            logging.error(f"Error loading model: {e}")
            raise

    def separate_voices(self, input_file, output_dir):
        """
        Separates voices from an input audio file and saves them to the output directory.
        Args:
            input_file (str): The path to the input audio file.
            output_dir (str): The directory to save the separated audio files.
        """
        if not self.model:
            self.load_model()

        logging.info(f"Separating voices from: {input_file}")

        try:
            # Create output directory if it doesn't exist
            os.makedirs(output_dir, exist_ok=True)

            # Perform separation
            est_sources = self.model.separate_file(path=input_file)

            # Save separated sources
            # The model I picked works best for 2 speakers
            num_speakers = est_sources.shape[2]
            logging.info(f"Detected {num_speakers} speakers.")

            for i in range(num_speakers):
                output_path = os.path.join(output_dir, f"speaker{i+1}.wav")
                # speechbrain returns 8k rate, so we save it as 8k
                torchaudio.save(output_path, est_sources[:, :, i].detach().cpu(), 8000)
                logging.info(f"Saved separated track: {output_path}")

            logging.info("Voice separation complete.")

        except FileNotFoundError:
            logging.error(f"Input file not found: {input_file}")
            raise
        except Exception as e:
            logging.error(f"An error occurred during voice separation: {e}")
            raise
