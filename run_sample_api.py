
from modules.sample_api import sample_api

if __name__ == "__main__":
    sample_api.run(
        host="127.0.0.1",
        port=5001,
        debug=False
    )
