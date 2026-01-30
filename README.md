# Text-to-CAD System

This project converts natural language prompts into engineering designs (DXF) with a 3D preview.

## Setup

1.  **Navigate to the project directory** (ensure you are in the folder containing `requirements.txt`).
2.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

## Running the Application

You need to run the Backend and Frontend in separate terminals.

### 1. Start the Backend API
```bash
uvicorn backend.main:app --reload
```
The API will run at `http://localhost:8000`.

### 2. Start the Frontend Interface
```bash
streamlit run frontend/app.py
```
The application will open in your browser (usually `http://localhost:8501`).

## Usage
1.  Enter a text prompt describing a piping system (e.g., "10m steel pipe connected to a valve").
2.  Click **Generate Design**.
3.  View the 3D visualization.
4.  Download the DXF file.
