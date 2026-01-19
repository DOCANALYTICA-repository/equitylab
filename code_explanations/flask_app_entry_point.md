# Flask Application Entry Point - Code Explanation

## Overview
This implementation creates a minimal Flask application entry point for EquityLab, a data-driven web application focused on explainable stock analysis for Indian markets.

## File Structure

### 1. app/__init__.py
The application factory module that contains the Flask app initialization.

**Key Components:**

- **`create_app()` function**: Application factory pattern that creates and configures the Flask application instance. This pattern is a best practice as it allows for easier testing and multiple app instances.

- **Configuration**:
  - `SECRET_KEY`: Set to a development key (should be changed in production)
  - `DEBUG`: Enabled for development mode

- **Routes**:
  - `@app.route('/')`: A health check endpoint that returns JSON with app status and description

- **App Instance**: The module creates and exports an `app` instance by calling `create_app()`

### 2. run.py
The main entry point script for running the Flask application.

**Key Components:**

- **Import**: Imports the Flask app instance from the `app` package
- **Main Guard**: Uses `if __name__ == '__main__':` to ensure the server only runs when the script is executed directly
- **Server Configuration**:
  - `debug=True`: Enables debug mode with auto-reload and detailed error pages
  - `host='127.0.0.1'`: Binds to localhost for security
  - `port=5000`: Standard Flask development port

## Usage

To run the application:
```bash
python run.py
```

The application will be available at: http://127.0.0.1:5000/

## Design Principles

1. **Clean Structure**: Separates app initialization from the entry point
2. **Application Factory Pattern**: Allows for better testing and scalability
3. **Debug Mode**: Enabled for development with auto-reload on code changes
4. **Professional Setup**: Suitable foundation for a data-driven web application

## Next Steps

This minimal setup can be extended with:
- Database integration
- Authentication and authorization
- API routes for stock analysis
- Data visualization endpoints
- Error handling and logging
- Environment-based configuration
