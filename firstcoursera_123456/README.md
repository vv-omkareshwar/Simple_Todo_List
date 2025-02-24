# FirstCoursera

FirstCoursera is a simple Python application that demonstrates basic greeting functionality. This project serves as an introductory example for Python programming and project structure.

## Installation

This project requires Python 3.x. No additional libraries are needed.

1. Clone the repository:
   ```
   git clone https://github.com/yourusername/firstcoursera_123456.git
   cd firstcoursera_123456
   ```

2. (Optional) Create and activate a virtual environment:
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
   ```

## Usage

To run the application, execute the following command from the project root:

```
python main.py
```

This will display a greeting message in the console.

## Project Structure

```
firstcoursera_123456/
├── README.md
├── config/
│   └── firstcoursera.json
├── main.py
├── src/
│   ├── __init__.py
│   └── greeting.py
└── tests/
    ├── __init__.py
    └── test_greeting.py
```

- `main.py`: The entry point of the application.
- `src/greeting.py`: Contains the core greeting functionality.
- `tests/test_greeting.py`: Includes unit tests for the greeting functionality.
- `config/firstcoursera.json`: Configuration file for the project. Refer to this file for any customizable options.

## Testing

To run the tests, execute the following command from the project root:

```
python -m unittest discover tests