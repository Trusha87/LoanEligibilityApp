import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

def log_message(msg):
    """Logs a simple message."""
    logging.info(msg)

def handle_error(e):
    """Logs and raises errors."""
    logging.error(f"Error: {e}")
    raise Exception(f"An error occurred: {e}")
