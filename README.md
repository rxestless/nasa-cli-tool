# NASA ASTEROID INFORMATION TOOL
#### Description:
A command-line interface (CLI) tool built in Python that fetches Near-Earth Object (NEO) data from NASA's NeoWs REST API and displays asteroid details in a terminal table. It can filter results to show only potentially hazardous asteroids and sort entries numerically by their NASA ID.
It has information for 32 different asteroids with each their name, id, diameter size, relative velocity, the time of their closest approach and if they're hazardous or not.

### Project Structure:
* **`main.py`**: Consists of the main requests, tabulate and argparse module. The NeoClient class handles all the requests and information gathering.
The Asteroid class filters, sorts and extracts all information about the asteroids from a json file.

* **`test_main.py`**: Consists of pytest unit tests that checks all corner cases verifying json extraction, sorting and tabular errors

* **`requirements.txt`**: Consists of all dependencies needed to run the actual program

### Usage
Run the tool from the terminal with optional flags:
* `python main.py` - Returns all asteroids in a tabular format
* `python main.py --hazardous` - Filters the table to display only potentially hazardous asteroids.
* `python main.py -s` or `python project.py --sort` - Sorts the asteroids in ascending order by ID number.
* `python main.py --hazardous -s` or `python main.py --hazardous --sort` - Sorts the asteroids that are hazardous in ascending order by their ID number.

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/rxestless/nasa-cli-tool.git
   cd nasa-cli-tool
   ```

2. **Install the required dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
### To check and run tests
 ```
 python test_main.py
 ```
