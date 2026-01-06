# PhotoMaster AI

AI-powered photo creation tool for creators, featuring a node-based workflow engine.

## Tech Stack

- **Frontend**: Electron, React, React Flow
- **Backend**: Python, FastAPI
- **AI Engine**: Nanobanana Pro API, Gemini

## Project Structure

- `frontend/`: React application (Renderer process)
- `backend/`: FastAPI server (Python logic)
- `electron/`: Electron main process
- `package.json`: Root scripts to run everything

## Setup

1. **Install Dependencies**

   ```bash
   # Install root dependencies (Electron, etc.)
   npm install

   # Install frontend dependencies
   cd frontend
   npm install
   cd ..
   
   # Install backend dependencies (Python)
   # Recommended to use a virtual environment
   cd backend
   pip install -r requirements.txt
   cd ..
   ```

2. **Configuration**

   Create a `.env` file in `backend/` based on `backend/config.py`.
   
   ```env
   NANOBANANA_API_KEY=your_key_here
   GEMINI_API_KEY=your_key_here
   ```

3. **Run Development**

   ```bash
   npm run dev
   ```
   This will start Backend (port 8000), Frontend (port 5173), and Electron simultaneously.

## Development Workflow

See `.agent/workflows/git_dev_flow.md` for git workflow instructions.
